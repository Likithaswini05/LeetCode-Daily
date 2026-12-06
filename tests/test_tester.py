import os
import unittest
from unittest.mock import patch

from src.tester import _sanitized_env, build_test_suite, run_tests


class TesterTests(unittest.TestCase):
    def test_sanitized_env_strips_secrets(self):
        with patch.dict(os.environ, {"GROQ_API_KEY": "secret-value", "OTHER_SECRET": "abc"}):
            env = _sanitized_env()
        self.assertNotIn("GROQ_API_KEY", env)
        self.assertNotIn("OTHER_SECRET", env)

    def test_runs_in_subprocess_and_passes(self):
        code = (
            "def solve(nums, target):\n"
            "    seen = {}\n"
            "    for i, num in enumerate(nums):\n"
            "        if target - num in seen:\n"
            "            return [seen[target - num], i]\n"
            "        seen[num] = i\n"
        )
        results = run_tests(
            code,
            [
                {"input": [[2, 7, 11, 15], 9], "expected": [0, 1]},
                {"input": [[3, 3], 6], "expected": [0, 1]},
            ],
        )
        self.assertEqual(len(results), 2)
        self.assertTrue(all(r["passed"] for r in results))

    def test_enforces_timeout_on_infinite_loop(self):
        code = "def solve(n):\n    while True:\n        n += 1\n"
        with self.assertRaises(TimeoutError):
            run_tests(code, [{"input": [1], "expected": 1}], timeout_seconds=1)

    def test_distinguishes_bool_from_int(self):
        code = "def solve(x):\n    return 1\n"
        with self.assertRaises(AssertionError):
            run_tests(code, [{"input": [0], "expected": True}])

    def test_build_test_suite_requires_edge_cases(self):
        problem = {
            "id": "two-sum",
            "examples": [{"input": [[2, 7], 9], "output": [0, 1]}],
        }
        with self.assertRaises(ValueError):
            build_test_suite(
                problem,
                [{"input": [[2, 7], 9], "expected": [0, 1]}],
                min_extra_cases=2,
            )

        suite = build_test_suite(
            problem,
            [
                {"input": [[2, 7], 9], "expected": [0, 1]},
                {"input": [[-3, 4, 3, 90], 0], "expected": [0, 2]},
                {"input": [[0, 0], 0], "expected": [0, 1]},
            ],
            min_extra_cases=2,
        )
        self.assertEqual(len(suite), 3)
        self.assertEqual(suite[0]["source"], "official_example")
        self.assertEqual(suite[1]["source"], "ai_edge_case")


if __name__ == "__main__":
    unittest.main()
