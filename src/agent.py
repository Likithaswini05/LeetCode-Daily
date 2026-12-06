from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

from src.generator import (
    DEFAULT_MODEL,
    GenerationError,
    ask_groq,
    create_groq_client,
    generate_and_verify_solution,
)
from src.progress import (
    BANK_PATH,
    DEFAULT_DAILY_COUNT,
    PROGRESS_PATH,
    ROOT,
    choose_problems,
    get_today_date,
    load_problems,
    record_daily_progress,
)
from src.tester import DEFAULT_TIMEOUT_SECONDS, run_tests
from src.validator import validate_code

OUTPUT_ROOT = ROOT / "solutions"

__all__ = [
    "DEFAULT_MODEL",
    "OUTPUT_ROOT",
    "ask_groq",
    "choose_problems",
    "load_problems",
    "main",
    "run_tests",
    "safe_slug",
    "validate_code",
    "write_solution",
]


def safe_slug(value: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "-", value.lower()).strip("-")


def _format_cell(value: Any) -> str:
    return json.dumps(value).replace("|", "\\|")


def _build_test_table(test_results: list[dict[str, Any]]) -> str:
    lines = [
        "| # | Type | Input | Expected | Actual | Status |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for item in test_results:
        label = "Example" if item.get("source") == "official_example" else "Edge Case"
        status = "PASS" if item.get("passed") else "FAIL"
        lines.append(
            f"| {item['case']} | {label} | `{_format_cell(item['input'])}` | "
            f"`{_format_cell(item['expected'])}` | `{_format_cell(item['actual'])}` | {status} |"
        )
    return "\n".join(lines)


def _next_problem_folder(date_folder: Path, problem_id: str, slot_index: int | None = None) -> Path:
    slug = safe_slug(problem_id)
    if slot_index is not None:
        return date_folder / f"{slot_index:02d}-{slug}"
    return date_folder / slug


def write_solution(
    problem: dict[str, Any],
    result: dict[str, Any],
    test_results: list[dict[str, Any]],
    date_folder: Path,
    slot_index: int | None = None,
    attempts: int = 1,
) -> dict[str, Any]:
    """Write solution files only after all test cases have passed."""
    if not test_results or not all(item.get("passed") for item in test_results):
        raise ValueError("Cannot save solution unless all test cases passed.")

    folder = _next_problem_folder(date_folder, problem["id"], slot_index=slot_index)
    folder.mkdir(parents=True, exist_ok=True)

    url = problem.get("url") or f"https://leetcode.com/problems/{problem['id']}/"
    code_text = result["code"].rstrip() + "\n"
    (folder / "solution.py").write_text(code_text, encoding="utf-8")

    test_table = _build_test_table(test_results)
    explanation = f"""# {problem['title']}

- **LeetCode Link:** [{url}]({url})
- **Difficulty:** {problem['difficulty']}
- **Algorithm Used:** {result['algorithm']}

## Problem Description

{problem['statement']}

## Beginner-Friendly Explanation

{result['explanation']}

## Example Walkthrough

{result['example_walkthrough']}

## Complexity Analysis

- **Time Complexity:** {result['time_complexity']}
- **Space Complexity:** {result['space_complexity']}

## Python Solution

```python
{code_text.rstrip()}
```

## Test Cases and Results ({len(test_results)} passed)

{test_table}
"""
    (folder / "explanation.md").write_text(explanation, encoding="utf-8")

    report = {
        "problem_id": problem["id"],
        "title": problem["title"],
        "url": url,
        "difficulty": problem["difficulty"],
        "algorithm": result["algorithm"],
        "time_complexity": result["time_complexity"],
        "space_complexity": result["space_complexity"],
        "attempts": attempts,
        "tests_passed": len(test_results),
        "folder": folder.name,
        "test_results": test_results,
    }
    (folder / "result.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def _write_daily_readme(date_folder: Path, today: str) -> None:
    reports: list[dict[str, Any]] = []
    for child in sorted(date_folder.iterdir()):
        result_file = child / "result.json"
        if child.is_dir() and result_file.exists():
            reports.append(json.loads(result_file.read_text(encoding="utf-8")))

    summary_lines = [
        f"- [{item['title']}](./{item.get('folder') or safe_slug(item['problem_id'])}/) "
        f"({item['difficulty']}, {item.get('algorithm', 'N/A')}) — "
        f"{item['tests_passed']} tests passed "
        f"([LeetCode]({item.get('url', '#')}))"
        for item in reports
    ]
    summary = "\n".join(summary_lines)
    (date_folder / "README.md").write_text(
        f"# Daily Practice — {today}\n\n"
        f"{summary}\n\n"
        "Generated with the LeetCode Daily AI Agent. Review each solution and submit manually on LeetCode.\n",
        encoding="utf-8",
    )


def _starting_slot(date_folder: Path) -> int:
    if not date_folder.exists():
        return 1
    existing_dirs = [d for d in date_folder.iterdir() if d.is_dir() and (d / "result.json").exists()]
    return len(existing_dirs) + 1


def main() -> int:
    load_dotenv(ROOT / ".env")
    api_key = (os.getenv("GROQ_API_KEY") or "").strip()
    if not api_key or api_key == "replace_with_your_key":
        print("ERROR: GROQ_API_KEY is missing. Add it to .env or GitHub Actions secrets.")
        return 2

    model = (os.getenv("GROQ_MODEL") or DEFAULT_MODEL).strip() or DEFAULT_MODEL
    timeout_seconds = int(os.getenv("SOLUTION_TIMEOUT_SECONDS", str(DEFAULT_TIMEOUT_SECONDS)))

    try:
        client = create_groq_client(api_key=api_key)
        selected, progress = choose_problems(
            count=DEFAULT_DAILY_COUNT,
            bank_path=BANK_PATH,
            progress_path=PROGRESS_PATH,
        )
    except (ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}")
        return 1

    today = get_today_date()
    date_folder = OUTPUT_ROOT / today
    slot = _starting_slot(date_folder)

    reports: list[dict[str, Any]] = []
    failures: list[str] = []

    for index, problem in enumerate(selected, start=1):
        print(f"[{index}/{len(selected)}] Generating: {problem['title']} ({problem['difficulty']})")
        try:
            result, test_results, attempts = generate_and_verify_solution(
                problem=problem,
                client=client,
                model=model,
                timeout_seconds=timeout_seconds,
            )
            date_folder.mkdir(parents=True, exist_ok=True)
            report = write_solution(
                problem=problem,
                result=result,
                test_results=test_results,
                date_folder=date_folder,
                slot_index=slot,
                attempts=attempts,
            )
            slot += 1
            reports.append(report)
            print(f"  PASS: {report['tests_passed']} tests passed (attempt {attempts})")
        except (GenerationError, ValueError, RuntimeError) as exc:
            failures.append(f"{problem['title']}: {exc}")
            print(f"  FAIL: {exc}")

    if reports:
        record_daily_progress(progress, today=today, reports=reports, progress_path=PROGRESS_PATH)
        _write_daily_readme(date_folder, today=today)

    if failures:
        print(
            f"Completed with {len(reports)}/{len(selected)} passing solutions. "
            f"{len(failures)} problem(s) failed and were not marked solved."
        )
        return 1

    try:
        display_path = date_folder.relative_to(ROOT)
    except ValueError:
        display_path = date_folder
    print(f"Completed {len(reports)} problems. Results saved to {display_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
