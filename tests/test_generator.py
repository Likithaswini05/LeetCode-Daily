import json
import unittest
from types import SimpleNamespace

import httpx
from groq import AuthenticationError, RateLimitError

from src.generator import GenerationError, ask_groq, generate_and_verify_solution, parse_ai_response


def _fake_response(payload_dict: dict) -> SimpleNamespace:
    return SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content=json.dumps(payload_dict)))]
    )


class _StubCompletions:
    def __init__(self, outcomes):
        self._outcomes = list(outcomes)
        self.calls = 0

    def create(self, **_kwargs):
        self.calls += 1
        item = self._outcomes.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


class _StubClient:
    def __init__(self, outcomes):
        self.chat = SimpleNamespace(completions=_StubCompletions(outcomes))


class GeneratorTests(unittest.TestCase):
    def setUp(self):
        self.problem = {
            "id": "two-sum",
            "title": "Two Sum",
            "url": "https://leetcode.com/problems/two-sum/",
            "difficulty": "Easy",
            "statement": "Find two indices that add up to target.",
            "examples": [{"input": [[2, 7, 11, 15], 9], "output": [0, 1]}],
        }

    def test_parse_ai_response_strips_markdown_fences(self):
        raw = json.dumps(
            {
                "code": "def solve(nums, target):\n    return [0, 1]",
                "algorithm": "Hash Map",
                "explanation": "Store visited numbers.",
                "example_walkthrough": "2 needs 7; found at index 1.",
                "time_complexity": "O(n)",
                "space_complexity": "O(n)",
                "tests": [{"input": [[2, 7], 9], "expected": [0, 1]}],
            }
        )
        parsed = parse_ai_response(f"```json\n{raw}\n```")
        self.assertEqual(parsed["algorithm"], "Hash Map")

    def test_ask_groq_retries_rate_limit_and_succeeds(self):
        req = httpx.Request("POST", "https://api.groq.com/openai/v1/chat/completions")
        resp = httpx.Response(429, request=req)
        rate_err = RateLimitError("Rate limit exceeded", response=resp, body=None)
        good_payload = {
            "code": "def solve(nums, target):\n    return [0, 1]",
            "algorithm": "Hash Map",
            "explanation": "Store seen values.",
            "example_walkthrough": "Step 1: check 2.",
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "tests": [
                {"input": [[3, 3], 6], "expected": [0, 1]},
                {"input": [[-1, 5, 1], 0], "expected": [0, 2]},
            ],
        }
        client = _StubClient([rate_err, _fake_response(good_payload)])
        result = ask_groq(self.problem, client, sleep_fn=lambda _s: None)
        self.assertEqual(result["algorithm"], "Hash Map")
        self.assertEqual(client.chat.completions.calls, 2)

    def test_ask_groq_does_not_retry_auth_error(self):
        req = httpx.Request("POST", "https://api.groq.com/openai/v1/chat/completions")
        resp = httpx.Response(401, request=req)
        auth_err = AuthenticationError("Invalid key", response=resp, body=None)
        client = _StubClient([auth_err])
        with self.assertRaises(GenerationError) as ctx:
            ask_groq(self.problem, client, sleep_fn=lambda _s: None)
        self.assertIn("GROQ_API_KEY", str(ctx.exception))
        self.assertEqual(client.chat.completions.calls, 1)

    def test_solution_repair_retry_fixes_failing_code(self):
        wrong_payload = {
            "code": "def solve(nums, target):\n    return [0, 0]",
            "algorithm": "Stub",
            "explanation": "Wrong attempt.",
            "example_walkthrough": "Wrong.",
            "time_complexity": "O(1)",
            "space_complexity": "O(1)",
            "tests": [
                {"input": [[3, 3], 6], "expected": [0, 1]},
                {"input": [[-1, 5, 1], 0], "expected": [0, 2]},
            ],
        }
        fixed_payload = {
            "code": (
                "def solve(nums, target):\n"
                "    seen = {}\n"
                "    for i, x in enumerate(nums):\n"
                "        if target - x in seen:\n"
                "            return [seen[target - x], i]\n"
                "        seen[x] = i\n"
            ),
            "algorithm": "Hash Map (One-Pass)",
            "explanation": "Use a dictionary to store number -> index.",
            "example_walkthrough": "2 stored at 0, then 7 matches 9 - 7 = 2.",
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "tests": [
                {"input": [[3, 3], 6], "expected": [0, 1]},
                {"input": [[-1, 5, 1], 0], "expected": [0, 2]},
            ],
        }
        client = _StubClient([_fake_response(wrong_payload), _fake_response(fixed_payload)])
        result, test_results, attempts = generate_and_verify_solution(
            self.problem, client, max_attempts=3, sleep_fn=lambda _s: None
        )
        self.assertEqual(attempts, 2)
        self.assertEqual(len(test_results), 3)
        self.assertTrue(all(r["passed"] for r in test_results))
        self.assertEqual(result["algorithm"], "Hash Map (One-Pass)")


if __name__ == "__main__":
    unittest.main()
