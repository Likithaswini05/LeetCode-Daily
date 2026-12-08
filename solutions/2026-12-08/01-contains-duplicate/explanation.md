# Contains Duplicate

- **LeetCode Link:** [https://leetcode.com/problems/contains-duplicate/](https://leetcode.com/problems/contains-duplicate/)
- **Difficulty:** Easy
- **Algorithm Used:** Hash Set (One-Pass)

## Problem Description

Given an integer array nums, return true if any value appears at least twice, otherwise return false.

## Beginner-Friendly Explanation

We walk through the array once, remembering every number we have already seen in a set. If we encounter a number that is already in the set, a duplicate exists and we return True. If the loop finishes without finding a duplicate, we return False. Sets give O(1) average‑time look‑ups, so this is efficient and easy to understand for beginners.

## Example Walkthrough

Input nums = [1,2,3,1]
- Start with empty set seen = {}
- x=1: not in seen → add → seen={1}
- x=2: not in seen → add → seen={1,2}
- x=3: not in seen → add → seen={1,2,3}
- x=1: 1 is already in seen → return True immediately

## Complexity Analysis

- **Time Complexity:** O(n) because we examine each element once, and set operations are O(1) on average
- **Space Complexity:** O(n) extra space for the set in the worst case when all elements are unique

## Python Solution

```python
def solve(*args):
    nums=args[0] if args else []
    seen=set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 2, 3, 1]]` | `true` | `true` | PASS |
| 2 | Example | `[[1, 2, 3, 4]]` | `false` | `false` | PASS |
| 3 | Edge Case | `[[]]` | `false` | `false` | PASS |
| 4 | Edge Case | `[[42]]` | `false` | `false` | PASS |
| 5 | Edge Case | `[[-1, -2, -3, -1]]` | `true` | `true` | PASS |
