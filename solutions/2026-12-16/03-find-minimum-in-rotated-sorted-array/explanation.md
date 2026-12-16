# Find Minimum in Rotated Sorted Array

- **LeetCode Link:** [https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)
- **Difficulty:** Medium
- **Algorithm Used:** Binary Search

## Problem Description

Given a sorted rotated array nums of unique elements, return the minimum element of this array.

## Beginner-Friendly Explanation

The array was originally sorted in increasing order and then rotated. The smallest element is the only place where the order breaks. By comparing the middle element with the rightmost element we can decide which half still contains the rotation point. Repeating this halving (binary search) narrows the interval until low == high, which points to the minimum. This runs in logarithmic time and uses only a few integer variables.

## Example Walkthrough

Start with nums=[3,4,5,1,2], lo=0, hi=4.
1) mid=2, nums[mid]=5, nums[hi]=2 -> 5>2, so the min is right of mid. Set lo=mid+1=3.
2) Now lo=3, hi=4, mid=3, nums[mid]=1, nums[hi]=2 -> 1<=2, so the min is at mid or left. Set hi=mid=3.
3) lo==hi==3, exit loop. Return nums[3]=1.

## Complexity Analysis

- **Time Complexity:** O(log n) because the search interval is halved each iteration.
- **Space Complexity:** O(1) only a few integer variables are used regardless of input size.

## Python Solution

```python
def solve(*args):
    nums=args[0] if args else []
    if not nums:
        return None
    lo=0
    hi=len(nums)-1
    while lo<hi:
        mid=(lo+hi)//2
        if nums[mid]>nums[hi]:
            lo=mid+1
        else:
            hi=mid
    return nums[lo]
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[3, 4, 5, 1, 2]]` | `1` | `1` | PASS |
| 2 | Example | `[[4, 5, 6, 7, 0, 1, 2]]` | `0` | `0` | PASS |
| 3 | Example | `[[11, 13, 15, 17]]` | `11` | `11` | PASS |
| 4 | Edge Case | `[[]]` | `null` | `null` | PASS |
| 5 | Edge Case | `[[-1]]` | `-1` | `-1` | PASS |
| 6 | Edge Case | `[[0, 1, 2, -3, -2, -1]]` | `-3` | `-3` | PASS |
