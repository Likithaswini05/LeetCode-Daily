import unittest

from src.validator import validate_code


class ValidatorTests(unittest.TestCase):
    def test_accepts_clean_solve_function_and_bitwise_ops(self):
        code = (
            "def solve(nums):\n"
            "    ans = 0\n"
            "    for x in nums:\n"
            "        ans ^= x\n"
            "    return ans\n"
        )
        tree = validate_code(code)
        self.assertIsNotNone(tree)

    def test_rejects_syntax_error(self):
        with self.assertRaises(ValueError):
            validate_code("def solve(nums:\n    return nums\n")

    def test_rejects_import(self):
        with self.assertRaises(ValueError):
            validate_code("import os\ndef solve():\n    return 1\n")

    def test_rejects_dunder_attribute(self):
        with self.assertRaises(ValueError):
            validate_code("def solve(x):\n    return x.__class__\n")

    def test_rejects_open_and_eval(self):
        for bad in (
            "def solve(p):\n    return open(p)\n",
            "def solve(s):\n    return eval(s)\n",
            "def solve(s):\n    return exec(s)\n",
        ):
            with self.assertRaises(ValueError):
                validate_code(bad)

    def test_rejects_top_level_side_effects(self):
        with self.assertRaises(ValueError):
            validate_code("x = 1\ndef solve():\n    return x\n")

    def test_rejects_missing_solve_function(self):
        with self.assertRaises(ValueError):
            validate_code("def helper(x):\n    return x\n")


if __name__ == "__main__":
    unittest.main()
