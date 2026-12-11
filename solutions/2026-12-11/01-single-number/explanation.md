# Single Number

- **LeetCode Link:** [https://leetcode.com/problems/single-number/](https://leetcode.com/problems/single-number/)
- **Difficulty:** Easy
- **Algorithm Used:** Bitwise XOR

## Problem Description

Given a non-empty array of integers nums where every element appears twice except for one, find and return that single one.

## Beginner-Friendly Explanation

We use the property that a^a=0 and a^0=a. If we XOR all numbers, every value that appears twice cancels out to 0, leaving only the single element.

## Example Walkthrough

Input list: [2,2,1]
Initialize res=0.
Step 1: res = 0 ^ 2 = 2
Step 2: res = 2 ^ 2 = 0 (pair cancels)
Step 3: res = 0 ^ 1 = 1
Loop ends, return res which is 1.

## Complexity Analysis

- **Time Complexity:** O(n) because we scan the list once.
- **Space Complexity:** O(1) only a few integer variables are used.

## Python Solution

```python
def solve(*args):
    nums=args[0]
    res=0
    for n in nums:
        res^=n
    return res
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[2, 2, 1]]` | `1` | `1` | PASS |
| 2 | Example | `[[4, 1, 2, 1, 2]]` | `4` | `4` | PASS |
| 3 | Example | `[[1]]` | `1` | `1` | PASS |
| 4 | Edge Case | `[[-1, -1, -2]]` | `-2` | `-2` | PASS |
| 5 | Edge Case | `[[0, 0, 2147483647]]` | `2147483647` | `2147483647` | PASS |
