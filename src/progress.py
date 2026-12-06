from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

ROOT = Path(__file__).resolve().parents[1]
BANK_PATH = ROOT / "problem_bank" / "problems.json"
PROGRESS_PATH = ROOT / "progress.json"
DEFAULT_DAILY_COUNT = 3
IST_FALLBACK = timezone(timedelta(hours=5, minutes=30), name="IST")


def get_today_date(tz_name: str | None = None) -> str:
    """Return today's YYYY-MM-DD date in IST (or configured LEETCODE_TIMEZONE)."""
    target_tz = tz_name or os.getenv("LEETCODE_TIMEZONE", "Asia/Kolkata")
    try:
        tz = ZoneInfo(target_tz)
    except ZoneInfoNotFoundError:
        tz = IST_FALLBACK if target_tz == "Asia/Kolkata" else datetime.now().astimezone().tzinfo or timezone.utc
    return datetime.now(tz).date().isoformat()


def load_problems(bank_path: Path = BANK_PATH) -> list[dict[str, Any]]:
    """Load and validate the problem bank, ensuring unique problem IDs."""
    data = json.loads(bank_path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or len(data) < DEFAULT_DAILY_COUNT:
        raise ValueError("The problem bank must contain at least 3 problems.")

    seen_ids: set[str] = set()
    normalized: list[dict[str, Any]] = []
    required_fields = {"id", "title", "difficulty", "statement", "examples"}

    for index, raw in enumerate(data, start=1):
        if not isinstance(raw, dict):
            raise ValueError(f"Problem #{index} in problems.json must be an object.")
        missing = required_fields - set(raw)
        if missing:
            raise ValueError(f"Problem #{index} is missing required fields: {sorted(missing)}")

        problem_id = str(raw["id"]).strip()
        if not problem_id:
            raise ValueError(f"Problem #{index} has an empty id.")
        if problem_id in seen_ids:
            raise ValueError(f"Duplicate problem id found in problem bank: '{problem_id}'")
        seen_ids.add(problem_id)

        item = dict(raw)
        item.setdefault("url", f"https://leetcode.com/problems/{problem_id}/")
        normalized.append(item)

    return normalized


def collect_solved_ids(progress: dict[str, Any]) -> set[str]:
    """Collect all previously solved problem IDs from solved_ids and days history."""
    solved: set[str] = set(progress.get("solved_ids", []))
    for day in progress.get("days", []):
        for problem_id in day.get("problems", []):
            solved.add(problem_id)
    return solved


def load_progress(progress_path: Path = PROGRESS_PATH) -> dict[str, Any]:
    """Load progress.json or initialize a clean structure."""
    if not progress_path.exists():
        return {"next_index": 0, "solved_ids": [], "days": []}
    data = json.loads(progress_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("progress.json must contain a JSON object.")
    data.setdefault("next_index", 0)
    data.setdefault("days", [])
    solved = list(dict.fromkeys([*data.get("solved_ids", []), *collect_solved_ids(data)]))
    data["solved_ids"] = solved
    return data


def choose_problems(
    count: int = DEFAULT_DAILY_COUNT,
    bank_path: Path = BANK_PATH,
    progress_path: Path = PROGRESS_PATH,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Select the next `count` unsolved problems without duplicates."""
    problems = load_problems(bank_path)
    progress = load_progress(progress_path)
    solved_ids = collect_solved_ids(progress)

    total = len(problems)
    start = int(progress.get("next_index", 0)) % total

    selected: list[dict[str, Any]] = []
    selected_ids: set[str] = set()
    last_selected_idx = start

    for offset in range(total):
        idx = (start + offset) % total
        candidate = problems[idx]
        pid = candidate["id"]
        if pid in solved_ids or pid in selected_ids:
            continue
        selected.append(candidate)
        selected_ids.add(pid)
        last_selected_idx = idx
        if len(selected) == count:
            break

    if len(selected) < count:
        remaining = total - len(solved_ids & {p["id"] for p in problems})
        raise RuntimeError(
            f"Not enough unsolved problems left to avoid duplicates: "
            f"need {count}, found {remaining} unsolved out of {total} in {bank_path.name}. "
            f"Add new problems to problem_bank/problems.json."
        )

    updated_progress = dict(progress)
    updated_progress["next_index"] = (last_selected_idx + 1) % total
    return selected, updated_progress


def record_daily_progress(
    progress: dict[str, Any],
    today: str,
    reports: list[dict[str, Any]],
    progress_path: Path = PROGRESS_PATH,
) -> dict[str, Any]:
    """Record verified passing problem reports into progress.json."""
    if not reports:
        return progress

    new_ids = [item["problem_id"] for item in reports]
    new_tests_passed = sum(int(item["tests_passed"]) for item in reports)

    solved_ids = list(dict.fromkeys([*progress.get("solved_ids", []), *new_ids]))
    days = list(progress.get("days", []))

    existing_day = next((day for day in days if day.get("date") == today), None)
    if existing_day is not None:
        existing_day["problems"] = list(dict.fromkeys([*existing_day.get("problems", []), *new_ids]))
        existing_day["tests_passed"] = int(existing_day.get("tests_passed", 0)) + new_tests_passed
    else:
        days.append(
            {
                "date": today,
                "problems": new_ids,
                "tests_passed": new_tests_passed,
            }
        )

    updated = {
        "next_index": int(progress.get("next_index", 0)),
        "total_solved": len(solved_ids),
        "last_run_date": today,
        "solved_ids": solved_ids,
        "days": days,
    }
    progress_path.write_text(json.dumps(updated, indent=2) + "\n", encoding="utf-8")
    return updated
