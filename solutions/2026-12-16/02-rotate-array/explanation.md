# Rotate Array

- **LeetCode Link:** [https://leetcode.com/problems/rotate-array/](https://leetcode.com/problems/rotate-array/)
- **Difficulty:** Medium
- **Algorithm Used:** Reversal

## Problem Description

Given an integer array nums, rotate the array to the right by k steps in-place, where k is non-negative, and return the rotated list.

## Beginner-Friendly Explanation

We first reverse the whole array, then reverse the first k elements and finally reverse the remaining n-k elements. This puts the last k elements at the front while keeping their original order, achieving an in-place rotation.

## Example Walkthrough

Initial nums=[1,2,3,4,5,6,7], k=3, n=7, k%=7 -> 3. Step1 reverse whole: [7,6,5,4,3,2,1]. Step2 reverse first k (first 3): [5,6,7,4,3,2,1]. Step3 reverse rest (from index 3): [5,6,7,1,2,3,4]. Return this list.

## Complexity Analysis

- **Time Complexity:** O(n) because each element is moved a constant number of times.
- **Space Complexity:** O(1) extra space since we only use a few variables and modify the list in place.

## Python Solution

```python
def solve(*args):
    nums=args[0]
    k=args[1]
    n=len(nums)
    if n==0:
        return nums
    k%=n
    nums.reverse()
    nums[:k]=reversed(nums[:k])
    nums[k:]=reversed(nums[k:])
    return nums
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 2, 3, 4, 5, 6, 7], 3]` | `[5, 6, 7, 1, 2, 3, 4]` | `[5, 6, 7, 1, 2, 3, 4]` | PASS |
| 2 | Example | `[[-1, -100, 3, 99], 2]` | `[3, 99, -1, -100]` | `[3, 99, -1, -100]` | PASS |
| 3 | Edge Case | `[[], 5]` | `[]` | `[]` | PASS |
| 4 | Edge Case | `[[1], 10]` | `[1]` | `[1]` | PASS |
| 5 | Edge Case | `[[1, 2, 3], 0]` | `[1, 2, 3]` | `[1, 2, 3]` | PASS |
| 6 | Edge Case | `[[1, 1, 2, 2], 2]` | `[2, 2, 1, 1]` | `[2, 2, 1, 1]` | PASS |
