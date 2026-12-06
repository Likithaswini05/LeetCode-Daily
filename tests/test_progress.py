import json
import tempfile
import unittest
from pathlib import Path

from src.progress import BANK_PATH, choose_problems, load_problems, record_daily_progress


class ProgressTests(unittest.TestCase):
    def test_curated_problem_bank_is_valid_and_unique(self):
        problems = load_problems(BANK_PATH)
        self.assertGreaterEqual(len(problems), 30)
        ids = [p["id"] for p in problems]
        self.assertEqual(len(ids), len(set(ids)))
        for p in problems:
            self.assertTrue(p["url"].startswith("https://leetcode.com/problems/"))

    def test_duplicate_prevention_skips_solved_and_blocks_exhaustion(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            bank_path = tmp_path / "problems.json"
            progress_path = tmp_path / "progress.json"

            sample_bank = [
                {
                    "id": f"prob-{i}",
                    "title": f"Prob {i}",
                    "difficulty": "Easy",
                    "statement": "Test",
                    "examples": [{"input": [i], "output": i}],
                }
                for i in range(5)
            ]
            bank_path.write_text(json.dumps(sample_bank), encoding="utf-8")
            progress_path.write_text(
                json.dumps(
                    {
                        "next_index": 0,
                        "days": [{"date": "2026-12-05", "problems": ["prob-0", "prob-2"], "tests_passed": 2}],
                    }
                ),
                encoding="utf-8",
            )

            selected, updated = choose_problems(count=3, bank_path=bank_path, progress_path=progress_path)
            self.assertEqual([p["id"] for p in selected], ["prob-1", "prob-3", "prob-4"])

            reports = [
                {"problem_id": p["id"], "tests_passed": 3}
                for p in selected
            ]
            record_daily_progress(updated, "2026-12-06", reports, progress_path=progress_path)

            # All 5 problems are now solved; next run must fail cleanly rather than repeat problems.
            with self.assertRaises(RuntimeError):
                choose_problems(count=3, bank_path=bank_path, progress_path=progress_path)


if __name__ == "__main__":
    unittest.main()
