# Two Sum

- **LeetCode Link:** [https://leetcode.com/problems/two-sum/](https://leetcode.com/problems/two-sum/)
- **Difficulty:** Easy
- **Algorithm Used:** Hash Map (One-Pass)

## Problem Description

Given an integer array nums and an integer target, return the indices of two distinct elements whose values add up to target. Exactly one answer exists. Return the indices in any order.

## Beginner-Friendly Explanation

We walk through the list once, storing each number's index in a dictionary. For each number we check if the value needed to reach the target has already been seen. If it has, we have both indices.

## Example Walkthrough

nums=[2,7,11,15], target=9
Iteration0: i=0, num=2, complement=7 not in seen, store seen[2]=0
Iteration1: i=1, num=7, complement=2 is in seen (index 0) -> return [0,1]

## Complexity Analysis

- **Time Complexity:** O(n) because we examine each element once and dictionary look‑ups are O(1) on average.
- **Space Complexity:** O(n) for the dictionary storing up to n elements.

## Python Solution

```python
def solve(*args):
    nums, target = args
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[2, 7, 11, 15], 9]` | `[0, 1]` | `[0, 1]` | PASS |
| 2 | Example | `[[3, 2, 4], 6]` | `[1, 2]` | `[1, 2]` | PASS |
| 3 | Example | `[[3, 3], 6]` | `[0, 1]` | `[0, 1]` | PASS |
| 4 | Edge Case | `[[1, 2, 3, 4, 5], 9]` | `[3, 4]` | `[3, 4]` | PASS |
| 5 | Edge Case | `[[-3, 4, 3, 90], 0]` | `[0, 2]` | `[0, 2]` | PASS |
