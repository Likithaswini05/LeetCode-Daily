# Binary Search

- **LeetCode Link:** [https://leetcode.com/problems/binary-search/](https://leetcode.com/problems/binary-search/)
- **Difficulty:** Easy
- **Algorithm Used:** Binary Search

## Problem Description

Given a sorted array of distinct integers nums and an integer target, return the index of target. If target is not present, return -1.

## Beginner-Friendly Explanation

We keep two pointers, left and right, that bound the part of the sorted array where the target could be. At each step we look at the middle element. If it equals the target we are done. If the middle element is smaller, the target must be to the right, so we move left to mid+1. If it is larger, the target must be to the left, so we move right to mid-1. Repeating this halves the search space each time, giving a logarithmic running time.

## Example Walkthrough

Initial array: [-1,0,3,5,9,12], target=9. left=0, right=5.
1st loop: mid=(0+5)//2=2, nums[2]=3 < 9 → left=3.
2nd loop: mid=(3+5)//2=4, nums[4]=9 == target → return 4.

## Complexity Analysis

- **Time Complexity:** O(log n) because the search interval is halved each iteration.
- **Space Complexity:** O(1) only a few integer variables are used regardless of input size.

## Python Solution

```python
def solve(*args):
    nums, target = args
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[-1, 0, 3, 5, 9, 12], 9]` | `4` | `4` | PASS |
| 2 | Example | `[[-1, 0, 3, 5, 9, 12], 2]` | `-1` | `-1` | PASS |
| 3 | Edge Case | `[[], 5]` | `-1` | `-1` | PASS |
| 4 | Edge Case | `[[10], 10]` | `0` | `0` | PASS |
| 5 | Edge Case | `[[10], -5]` | `-1` | `-1` | PASS |
