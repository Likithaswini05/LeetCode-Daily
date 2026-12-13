# Search Insert Position

- **LeetCode Link:** [https://leetcode.com/problems/search-insert-position/](https://leetcode.com/problems/search-insert-position/)
- **Difficulty:** Easy
- **Algorithm Used:** Binary Search

## Problem Description

Given a sorted array of distinct integers nums and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

## Beginner-Friendly Explanation

We keep two pointers, lo and hi, that delimit the part of the array where the answer can be. At each step we look at the middle element. If it is smaller than the target we know the answer must be to the right, so we move lo past mid. Otherwise the answer is at mid or to the left, so we move hi to mid. When lo meets hi we have the smallest index where target could be inserted, which is also the index of target if it exists.

## Example Walkthrough

For nums=[1,3,5,6] and target=5:
- Start lo=0, hi=4.
- mid=(0+4)//2=2, nums[2]=5 which is not < target, so hi=2.
- Now lo=0, hi=2. mid=(0+2)//2=1, nums[1]=3 < target, so lo=2.
- lo==hi==2, loop ends. Return 2, the correct position of 5.

## Complexity Analysis

- **Time Complexity:** O(log n) because the search interval is halved each iteration.
- **Space Complexity:** O(1) only a few integer variables are used regardless of input size.

## Python Solution

```python
def solve(*args):
    nums, target = args
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 3, 5, 6], 5]` | `2` | `2` | PASS |
| 2 | Example | `[[1, 3, 5, 6], 2]` | `1` | `1` | PASS |
| 3 | Example | `[[1, 3, 5, 6], 7]` | `4` | `4` | PASS |
| 4 | Edge Case | `[[], 5]` | `0` | `0` | PASS |
| 5 | Edge Case | `[[-10, -5, 0, 5], -7]` | `1` | `1` | PASS |
