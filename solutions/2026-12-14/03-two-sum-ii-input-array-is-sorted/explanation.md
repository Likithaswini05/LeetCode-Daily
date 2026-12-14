# Two Sum II - Input Array Is Sorted

- **LeetCode Link:** [https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)
- **Difficulty:** Medium
- **Algorithm Used:** Two Pointers

## Problem Description

Given a 1-indexed array of integers numbers sorted in non-decreasing order, find two numbers such that they add up to target and return their 1-indexed positions [index1, index2].

## Beginner-Friendly Explanation

Because the array is sorted, we can start with one pointer at the beginning (the smallest number) and one at the end (the largest number). If their sum is too small we move the left pointer rightward to increase the sum; if the sum is too large we move the right pointer leftward to decrease the sum. When the sum equals the target we have found the answer. This runs in linear time and uses only constant extra space.

## Example Walkthrough

Input: numbers = [2,7,11,15], target = 9
Initialize left=0 (value 2), right=3 (value 15).
Step 1: sum = 2+15 = 17 > 9 → move right leftward: right=2 (value 11).
Step 2: sum = 2+11 = 13 > 9 → move right leftward: right=1 (value 7).
Step 3: sum = 2+7 = 9 == target → return [left+1, right+1] = [1,2].

## Complexity Analysis

- **Time Complexity:** O(n) because each element is inspected at most once by moving the two pointers toward each other.
- **Space Complexity:** O(1) extra space; only a few integer variables are used regardless of input size.

## Python Solution

```python
def solve(*args):
    numbers, target = args
    left, right = 0, len(numbers) - 1
    while left < right:
        s = numbers[left] + numbers[right]
        if s == target:
            return [left + 1, right + 1]
        elif s < target:
            left += 1
        else:
            right -= 1
    return []
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[2, 7, 11, 15], 9]` | `[1, 2]` | `[1, 2]` | PASS |
| 2 | Example | `[[2, 3, 4], 6]` | `[1, 3]` | `[1, 3]` | PASS |
| 3 | Example | `[[-1, 0], -1]` | `[1, 2]` | `[1, 2]` | PASS |
| 4 | Edge Case | `[[1, 1], 2]` | `[1, 2]` | `[1, 2]` | PASS |
| 5 | Edge Case | `[[-3, -2, -1, 0, 1, 2, 3], 0]` | `[1, 7]` | `[1, 7]` | PASS |
