# Remove Duplicates from Sorted Array

- **LeetCode Link:** [https://leetcode.com/problems/remove-duplicates-from-sorted-array/](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
- **Difficulty:** Easy
- **Algorithm Used:** Two Pointers

## Problem Description

Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once in the first k slots of nums, and return k.

## Beginner-Friendly Explanation

Because the array is already sorted, equal values are next to each other. We keep one pointer (i) at the last unique element we have placed and scan the array with another pointer (j). Whenever we see a new value (nums[j]!=nums[i]) we move i forward and copy the new value there. After the scan, the first i+1 positions contain all distinct numbers and i+1 is the count k.

## Example Walkthrough

Input nums = [1,1,2]
Start: i=0 (nums[0]=1)
j=1 -> nums[1]=1 equals nums[i], nothing changes.
j=2 -> nums[2]=2 differs from nums[i]=1, so i becomes 1 and nums[1] is set to 2.
End of loop: i=1, so return i+1 = 2. The array now looks like [1,2,2] and the first 2 slots are the unique values.

## Complexity Analysis

- **Time Complexity:** O(n) because we scan the list once.
- **Space Complexity:** O(1) extra space, we only use a few integer variables.

## Python Solution

```python
def solve(nums):
    if not nums:
        return 0
    i = 0
    for j in range(1, len(nums)):
        if nums[j] != nums[i]:
            i += 1
            nums[i] = nums[j]
    return i+1
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 1, 2]]` | `2` | `2` | PASS |
| 2 | Example | `[[0, 0, 1, 1, 1, 2, 2, 3, 3, 4]]` | `5` | `5` | PASS |
| 3 | Edge Case | `[[]]` | `0` | `0` | PASS |
| 4 | Edge Case | `[[5]]` | `1` | `1` | PASS |
| 5 | Edge Case | `[[2, 2, 2, 2]]` | `1` | `1` | PASS |
