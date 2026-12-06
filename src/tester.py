"""Isolated subprocess test runner for AI-generated Python solutions.

Defense-in-depth layers applied before and during execution:
1. Static AST allowlist & syntax validation via ``src.validator.validate_code``.
2. Execution inside a separate ``python -I`` (isolated mode) child process with a
   stripped environment (no ``GROQ_API_KEY`` or host secrets) and a temporary working directory.
3. Restricted ``__builtins__`` namespace inside the child process.
4. Cross-platform wall-clock timeout enforced by ``subprocess.run(..., timeout=...)``.
5. POSIX resource limits (``RLIMIT_CPU``, ``RLIMIT_FSIZE``, ``RLIMIT_AS``) on Linux/macOS.

Sandbox limitations:
- This is NOT an OS-level container, VM, or seccomp/AppArmor jail.
- Windows does not support POSIX ``resource.setrlimit`` memory or file-size limits,
  so memory caps rely on the AST allowlist and the parent process wall-clock timeout.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from typing import Any

from src.validator import SAFE_BUILTINS, validate_code

DEFAULT_TIMEOUT_SECONDS = 5

_SUBPROCESS_RUNNER = r"""
import builtins
import copy
import json
import sys

try:
    import resource
except ImportError:
    resource = None


def apply_posix_limits(timeout_seconds: int) -> None:
    if resource is None:
        return
    limits = [
        (resource.RLIMIT_CPU, (timeout_seconds + 1, timeout_seconds + 1)),
        (resource.RLIMIT_FSIZE, (0, 0)),
        (resource.RLIMIT_AS, (512 * 1024 * 1024, 512 * 1024 * 1024)),
    ]
    for limit_name, (soft, hard) in limits:
        try:
            current_soft, current_hard = resource.getrlimit(limit_name)
            if current_hard != resource.RLIM_INFINITY:
                hard = min(hard, current_hard)
                soft = min(soft, hard)
            resource.setrlimit(limit_name, (soft, hard))
        except (OSError, ValueError):
            pass


def values_match(actual, expected) -> bool:
    if isinstance(actual, bool) != isinstance(expected, bool):
        return False
    return actual == expected


def main() -> int:
    payload = json.loads(sys.stdin.read())
    code = payload["code"]
    cases = payload["cases"]
    builtin_names = payload["safe_builtins"]
    timeout_seconds = int(payload["timeout_seconds"])

    apply_posix_limits(timeout_seconds)

    safe_builtins = {name: getattr(builtins, name) for name in builtin_names}
    namespace = {"__builtins__": safe_builtins}
    compiled = compile(code, "<generated-solution>", "exec")
    exec(compiled, namespace, namespace)
    solve = namespace["solve"]

    results = []
    for index, case in enumerate(cases, start=1):
        args = copy.deepcopy(case["input"])
        expected = case["expected"]
        actual = solve(*args)
        passed = values_match(actual, expected)
        results.append(
            {
                "case": index,
                "source": case.get("source", "test"),
                "input": case["input"],
                "expected": expected,
                "actual": actual,
                "passed": passed,
            }
        )
        if not passed:
            sys.stdout.write(json.dumps({"ok": False, "failed_index": index, "results": results}))
            return 0

    sys.stdout.write(json.dumps({"ok": True, "results": results}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
"""


def _sanitized_env() -> dict[str, str]:
    """Return a minimal environment without secrets such as GROQ_API_KEY."""
    env: dict[str, str] = {}
    if sys.platform == "win32":
        for key in ("SYSTEMROOT", "WINDIR"):
            value = os.environ.get(key)
            if value:
                env[key] = value
    return env


def validate_test_cases(cases: list[dict[str, Any]]) -> None:
    """Validate structure and JSON-serializability of test cases."""
    if not isinstance(cases, list) or not cases:
        raise ValueError("Test cases must be a non-empty list.")
    for index, case in enumerate(cases, start=1):
        if not isinstance(case, dict):
            raise ValueError(f"Test case {index} must be an object.")
        if "input" not in case or not isinstance(case["input"], list):
            raise ValueError(f"Test case {index} must have an 'input' list of positional arguments.")
        if "expected" not in case:
            raise ValueError(f"Test case {index} must include an 'expected' value.")
    try:
        json.dumps(cases)
    except TypeError as exc:
        raise ValueError(f"Test cases must be JSON-serializable: {exc}") from exc


def build_test_suite(
    problem: dict[str, Any],
    generated_tests: list[dict[str, Any]],
    min_extra_cases: int = 2,
) -> list[dict[str, Any]]:
    """Combine official problem examples with AI-generated edge-case tests."""
    validate_test_cases(generated_tests)

    suite: list[dict[str, Any]] = []
    seen_inputs: set[str] = set()

    for example in problem.get("examples", []):
        key = json.dumps(example["input"], sort_keys=True)
        if key not in seen_inputs:
            seen_inputs.add(key)
            suite.append(
                {
                    "input": example["input"],
                    "expected": example["output"],
                    "source": "official_example",
                }
            )

    extra_count = 0
    for case in generated_tests:
        key = json.dumps(case["input"], sort_keys=True)
        if key in seen_inputs:
            continue
        seen_inputs.add(key)
        suite.append(
            {
                "input": case["input"],
                "expected": case["expected"],
                "source": "ai_edge_case",
            }
        )
        extra_count += 1

    if extra_count < min_extra_cases:
        raise ValueError(
            f"Generated tests must include at least {min_extra_cases} unique edge cases beyond the problem examples (got {extra_count})."
        )

    return suite


def run_tests(
    code: str,
    cases: list[dict[str, Any]],
    timeout_seconds: int = DEFAULT_TIMEOUT_SECONDS,
) -> list[dict[str, Any]]:
    """Validate generated code and execute test cases in an isolated subprocess."""
    validate_code(code)
    validate_test_cases(cases)

    payload = json.dumps(
        {
            "code": code,
            "cases": cases,
            "safe_builtins": sorted(SAFE_BUILTINS.keys()),
            "timeout_seconds": timeout_seconds,
        }
    )

    with tempfile.TemporaryDirectory(prefix="leetcode-sandbox-") as sandbox_dir:
        try:
            completed = subprocess.run(
                [sys.executable, "-I", "-c", _SUBPROCESS_RUNNER],
                input=payload,
                capture_output=True,
                text=True,
                timeout=timeout_seconds,
                cwd=sandbox_dir,
                env=_sanitized_env(),
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            raise TimeoutError(
                f"Generated solution exceeded the {timeout_seconds}-second execution limit."
            ) from exc

    if completed.returncode != 0:
        stderr = (completed.stderr or "").strip()
        raise RuntimeError(
            f"Sandboxed execution failed (exit code {completed.returncode}): {stderr or 'unknown runtime error'}"
        )

    try:
        output = json.loads(completed.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(
            "Sandboxed execution returned invalid JSON output."
        ) from exc

    results = output["results"]
    if not output.get("ok"):
        failed = results[-1]
        raise AssertionError(
            f"Test {failed['case']} failed on input {failed['input']!r}: "
            f"expected {failed['expected']!r}, got {failed['actual']!r}"
        )

    return results
