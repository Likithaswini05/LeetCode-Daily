import json
import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from src import agent
from src.agent import run_tests, validate_code


def _make_solution_payload(code: str, extra_tests: list[dict]) -> dict:
    return {
        "code": code,
        "algorithm": "Optimal Approach",
        "explanation": "Beginner-friendly step-by-step explanation.",
        "example_walkthrough": "Walkthrough of the first example.",
        "time_complexity": "O(n)",
        "space_complexity": "O(n)",
        "tests": extra_tests,
    }


class AgentValidationTests(unittest.TestCase):
    def test_valid_solution(self):
        code = (
            "def solve(nums, target):\n"
            "    for i in range(len(nums)):\n"
            "        for j in range(i + 1, len(nums)):\n"
            "            if nums[i] + nums[j] == target:\n"
            "                return [i, j]\n"
        )
        results = run_tests(code, [{"input": [[2, 7, 11], 9], "expected": [0, 1]}])
        self.assertTrue(results[0]["passed"])

    def test_rejects_import(self):
        with self.assertRaises(ValueError):
            validate_code("import os\ndef solve():\n    return 1\n")

    def test_rejects_dunder_attribute(self):
        with self.assertRaises(ValueError):
            validate_code("def solve(x):\n    return x.__class__\n")


class AgentEndToEndTests(unittest.TestCase):
    def test_missing_api_key_returns_code_2(self):
        with patch("src.agent.load_dotenv"), patch.dict(os.environ, {}, clear=True):
            exit_code = agent.main()
        self.assertEqual(exit_code, 2)

    def test_daily_run_saves_three_solutions_and_updates_progress(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            bank_path = tmp_path / "problems.json"
            progress_path = tmp_path / "progress.json"
            output_root = tmp_path / "solutions"

            problems = [
                {
                    "id": "two-sum",
                    "title": "Two Sum",
                    "url": "https://leetcode.com/problems/two-sum/",
                    "difficulty": "Easy",
                    "statement": "Find two indices.",
                    "examples": [{"input": [[2, 7], 9], "output": [0, 1]}],
                },
                {
                    "id": "contains-duplicate",
                    "title": "Contains Duplicate",
                    "url": "https://leetcode.com/problems/contains-duplicate/",
                    "difficulty": "Easy",
                    "statement": "Check duplicates.",
                    "examples": [{"input": [[1, 2, 1]], "output": True}],
                },
                {
                    "id": "single-number",
                    "title": "Single Number",
                    "url": "https://leetcode.com/problems/single-number/",
                    "difficulty": "Easy",
                    "statement": "Find single number.",
                    "examples": [{"input": [[2, 2, 1]], "output": 1}],
                },
            ]
            bank_path.write_text(json.dumps(problems), encoding="utf-8")
            progress_path.write_text(json.dumps({"next_index": 0, "days": []}), encoding="utf-8")

            responses = [
                _make_solution_payload(
                    "def solve(nums, target):\n"
                    "    seen = {}\n"
                    "    for i, x in enumerate(nums):\n"
                    "        if target - x in seen:\n"
                    "            return [seen[target - x], i]\n"
                    "        seen[x] = i\n",
                    [
                        {"input": [[3, 3], 6], "expected": [0, 1]},
                        {"input": [[-1, 5, 1], 0], "expected": [0, 2]},
                    ],
                ),
                _make_solution_payload(
                    "def solve(nums):\n    return len(nums) != len(set(nums))\n",
                    [
                        {"input": [[1, 2, 3]], "expected": False},
                        {"input": [[]], "expected": False},
                    ],
                ),
                _make_solution_payload(
                    "def solve(nums):\n    ans = 0\n    for x in nums:\n        ans ^= x\n    return ans\n",
                    [
                        {"input": [[4, 1, 2, 1, 2]], "expected": 4},
                        {"input": [[7]], "expected": 7},
                    ],
                ),
            ]

            class _FakeCompletions:
                def create(self, **_kwargs):
                    payload = responses.pop(0)
                    return SimpleNamespace(
                        choices=[SimpleNamespace(message=SimpleNamespace(content=json.dumps(payload)))]
                    )

            fake_client = SimpleNamespace(chat=SimpleNamespace(completions=_FakeCompletions()))

            with (
                patch("src.agent.load_dotenv"),
                patch.dict(os.environ, {"GROQ_API_KEY": "gsk_test_dummy"}, clear=True),
                patch("src.agent.create_groq_client", return_value=fake_client),
                patch("src.agent.BANK_PATH", bank_path),
                patch("src.agent.PROGRESS_PATH", progress_path),
                patch("src.agent.OUTPUT_ROOT", output_root),
                patch("src.agent.get_today_date", return_value="2026-12-06"),
            ):
                exit_code = agent.main()

            self.assertEqual(exit_code, 0)
            day_dir = output_root / "2026-12-06"
            self.assertTrue((day_dir / "01-two-sum" / "solution.py").exists())
            self.assertTrue((day_dir / "02-contains-duplicate" / "explanation.md").exists())
            self.assertTrue((day_dir / "03-single-number" / "result.json").exists())
            self.assertTrue((day_dir / "README.md").exists())

            explanation_text = (day_dir / "01-two-sum" / "explanation.md").read_text(encoding="utf-8")
            for required_heading in (
                "LeetCode Link:",
                "Algorithm Used:",
                "## Problem Description",
                "## Beginner-Friendly Explanation",
                "## Example Walkthrough",
                "## Complexity Analysis",
                "## Python Solution",
                "## Test Cases and Results",
            ):
                self.assertIn(required_heading, explanation_text)

            saved_progress = json.loads(progress_path.read_text(encoding="utf-8"))
            self.assertEqual(saved_progress["total_solved"], 3)
            self.assertEqual(saved_progress["solved_ids"], ["two-sum", "contains-duplicate", "single-number"])
            self.assertEqual(len(saved_progress["days"]), 1)

    def test_failed_solution_is_not_saved_or_marked_solved(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            bank_path = tmp_path / "problems.json"
            progress_path = tmp_path / "progress.json"
            output_root = tmp_path / "solutions"

            problems = [
                {
                    "id": f"p{i}",
                    "title": f"Problem {i}",
                    "difficulty": "Easy",
                    "statement": "Return x.",
                    "examples": [{"input": [1], "output": 1}],
                }
                for i in range(3)
            ]
            bank_path.write_text(json.dumps(problems), encoding="utf-8")
            progress_path.write_text(json.dumps({"next_index": 0, "days": []}), encoding="utf-8")

            bad_payload = _make_solution_payload(
                "def solve(x):\n    return 999\n",
                [
                    {"input": [2], "expected": 2},
                    {"input": [0], "expected": 0},
                ],
            )

            class _AlwaysFailCompletions:
                def create(self, **_kwargs):
                    return SimpleNamespace(
                        choices=[SimpleNamespace(message=SimpleNamespace(content=json.dumps(bad_payload)))]
                    )

            fake_client = SimpleNamespace(chat=SimpleNamespace(completions=_AlwaysFailCompletions()))

            with (
                patch("src.agent.load_dotenv"),
                patch.dict(os.environ, {"GROQ_API_KEY": "gsk_test_dummy"}, clear=True),
                patch("src.agent.create_groq_client", return_value=fake_client),
                patch("src.agent.BANK_PATH", bank_path),
                patch("src.agent.PROGRESS_PATH", progress_path),
                patch("src.agent.OUTPUT_ROOT", output_root),
                patch("src.agent.get_today_date", return_value="2026-12-06"),
                patch("src.generator.time.sleep", return_value=None),
            ):
                exit_code = agent.main()

            self.assertEqual(exit_code, 1)
            self.assertFalse((output_root / "2026-12-06").exists())
            saved_progress = json.loads(progress_path.read_text(encoding="utf-8"))
            self.assertEqual(saved_progress["days"], [])


if __name__ == "__main__":
    unittest.main()
