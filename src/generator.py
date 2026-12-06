from __future__ import annotations

import json
import re
import time
from typing import Any, Callable

from groq import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    Groq,
    GroqError,
    InternalServerError,
    NotFoundError,
    RateLimitError,
)

from src.tester import DEFAULT_TIMEOUT_SECONDS as TEST_TIMEOUT_SECONDS
from src.tester import build_test_suite, run_tests, validate_test_cases

DEFAULT_MODEL = "openai/gpt-oss-120b"
DEFAULT_API_TIMEOUT = 45.0
MAX_API_RETRIES = 3
MAX_SOLUTION_ATTEMPTS = 3

REQUIRED_RESPONSE_KEYS = {
    "code",
    "algorithm",
    "explanation",
    "example_walkthrough",
    "time_complexity",
    "space_complexity",
    "tests",
}


class GenerationError(RuntimeError):
    """Raised when Groq fails to return a valid response after retries."""


def create_groq_client(api_key: str, timeout: float = DEFAULT_API_TIMEOUT) -> Groq:
    """Create an official Groq SDK client without exposing credentials."""
    cleaned = api_key.strip()
    if not cleaned:
        raise ValueError("GROQ_API_KEY cannot be empty.")
    return Groq(api_key=cleaned, timeout=timeout, max_retries=0)


def _strip_markdown_fences(raw_text: str) -> str:
    text = raw_text.strip()
    fenced = re.match(r"^```(?:json)?\s*\n(.*?)\n```$", text, flags=re.DOTALL | re.IGNORECASE)
    if fenced:
        return fenced.group(1).strip()
    return text


def parse_ai_response(content: str) -> dict[str, Any]:
    """Parse and validate the structured JSON payload returned by Groq."""
    if not isinstance(content, str) or not content.strip():
        raise ValueError("AI returned an empty response.")

    cleaned = _strip_markdown_fences(content)
    try:
        result = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise ValueError(f"AI response was not valid JSON: {exc.msg}") from exc

    if not isinstance(result, dict):
        raise ValueError("AI response JSON must be an object.")

    missing = REQUIRED_RESPONSE_KEYS - set(result)
    if missing:
        raise ValueError(f"AI response is missing required keys: {sorted(missing)}")

    string_keys = (
        "code",
        "algorithm",
        "explanation",
        "example_walkthrough",
        "time_complexity",
        "space_complexity",
    )
    for key in string_keys:
        if not isinstance(result[key], str) or not result[key].strip():
            raise ValueError(f"AI response field '{key}' must be a non-empty string.")

    validate_test_cases(result["tests"])
    return result


def build_prompt(problem: dict[str, Any], feedback: str | None = None) -> str:
    """Build a structured prompt for generating a clean interview-ready solution."""
    prompt = f"""
Create a beginner-friendly, interview-ready Python solution for this coding problem.

Problem: {problem['title']}
LeetCode URL: {problem.get('url', f"https://leetcode.com/problems/{problem['id']}/")}
Difficulty: {problem['difficulty']}
Statement: {problem['statement']}
Examples: {json.dumps(problem['examples'])}

Return ONLY valid JSON with exactly these keys:
- code: Python source containing ONLY one top-level function named solve(*args). Do not use imports, classes, helper functions outside solve, file/network/process access, eval, exec, dunder attributes, or reflection. Use only basic Python built-ins (such as abs, all, any, bool, chr, dict, divmod, enumerate, float, int, len, list, max, min, ord, pow, range, reversed, round, set, sorted, str, sum, tuple, zip). Do not include markdown fences.
- algorithm: Short name of the algorithm or pattern used (e.g., "Hash Map (One-Pass)", "Two Pointers", "Kadane's Algorithm").
- explanation: Clear explanation in simple English suitable for a beginner.
- example_walkthrough: Step-by-step walkthrough of the first example showing how variables change.
- time_complexity: Big-O time complexity with a brief reason.
- space_complexity: Big-O auxiliary space complexity with a brief reason.
- tests: Array of objects with "input" (array of positional arguments for solve) and "expected" (expected return value). Include all given examples PLUS at least 2 useful edge cases (such as empty/minimum inputs, duplicates, negative numbers, or boundary values).

For in-place array tasks, solve must modify the list and return the resulting list (unless the problem asks to return a count such as k).
""".strip()

    if feedback:
        prompt += (
            "\n\nYour previous attempt failed validation or tests with this error:\n"
            f"{feedback}\n"
            "Fix the bug and return a complete corrected JSON response."
        )
    return prompt


def _backoff_delay(attempt: int, base_delay: float = 1.5) -> float:
    return min(base_delay * (2 ** (attempt - 1)), 12.0)


def ask_groq(
    problem: dict[str, Any],
    client: Groq,
    model: str = DEFAULT_MODEL,
    feedback: str | None = None,
    max_api_retries: int = MAX_API_RETRIES,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> dict[str, Any]:
    """Call Groq chat completions with error handling, retries, and response validation."""
    prompt = build_prompt(problem, feedback=feedback)
    last_error: Exception | None = None

    for attempt in range(1, max_api_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a careful Python algorithms tutor. Output valid JSON only.",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.15,
                response_format={"type": "json_object"},
                max_completion_tokens=5000,
            )
            choices = getattr(response, "choices", None) or []
            if not choices or not getattr(choices[0], "message", None):
                raise ValueError("Groq API returned no completion choices.")
            content = choices[0].message.content or ""
            return parse_ai_response(content)

        except AuthenticationError as exc:
            raise GenerationError(
                "Groq authentication failed. Verify that GROQ_API_KEY is valid."
            ) from exc

        except (BadRequestError, NotFoundError) as exc:
            raise GenerationError(
                f"Groq rejected the request for model '{model}': {exc}"
            ) from exc

        except (RateLimitError, APITimeoutError, APIConnectionError, InternalServerError) as exc:
            last_error = exc
            if attempt < max_api_retries:
                sleep_fn(_backoff_delay(attempt))
                continue
            raise GenerationError(
                f"Groq API request failed after {max_api_retries} attempts ({type(exc).__name__})."
            ) from exc

        except APIStatusError as exc:
            last_error = exc
            status = getattr(exc, "status_code", 500)
            if status >= 500 and attempt < max_api_retries:
                sleep_fn(_backoff_delay(attempt))
                continue
            raise GenerationError(
                f"Groq API returned status {status}: {type(exc).__name__}"
            ) from exc

        except ValueError as exc:
            last_error = exc
            if attempt < max_api_retries:
                sleep_fn(_backoff_delay(attempt, base_delay=0.5))
                continue
            raise GenerationError(
                f"Groq returned an invalid response after {max_api_retries} attempts: {exc}"
            ) from exc

        except GroqError as exc:
            raise GenerationError(f"Unexpected Groq SDK error: {type(exc).__name__}") from exc

    raise GenerationError(f"Groq request failed: {last_error}")


def generate_and_verify_solution(
    problem: dict[str, Any],
    client: Groq,
    model: str = DEFAULT_MODEL,
    max_attempts: int = MAX_SOLUTION_ATTEMPTS,
    timeout_seconds: int = TEST_TIMEOUT_SECONDS,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> tuple[dict[str, Any], list[dict[str, Any]], int]:
    """Generate a solution and retry with failure feedback until all tests pass."""
    feedback: str | None = None
    last_error: Exception | None = None

    for attempt in range(1, max_attempts + 1):
        result = ask_groq(
            problem=problem,
            client=client,
            model=model,
            feedback=feedback,
            sleep_fn=sleep_fn,
        )
        try:
            test_suite = build_test_suite(problem, result["tests"])
            test_results = run_tests(
                result["code"],
                test_suite,
                timeout_seconds=timeout_seconds,
            )
            return result, test_results, attempt
        except (ValueError, AssertionError, TimeoutError, RuntimeError) as exc:
            last_error = exc
            feedback = str(exc)
            print(f"  Attempt {attempt}/{max_attempts} failed verification: {exc}")

    raise GenerationError(
        f"Solution for '{problem['title']}' failed verification after {max_attempts} attempts. "
        f"Last error: {last_error}"
    )
