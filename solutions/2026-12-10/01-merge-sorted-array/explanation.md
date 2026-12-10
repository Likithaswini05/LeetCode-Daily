# Merge Sorted Array

- **LeetCode Link:** [https://leetcode.com/problems/merge-sorted-array/](https://leetcode.com/problems/merge-sorted-array/)
- **Difficulty:** Easy
- **Algorithm Used:** Two Pointers

## Problem Description

You are given two non-decreasing integer arrays nums1 and nums2, and two integers m and n representing the number of initialized elements in nums1 and nums2. nums1 has length m + n with trailing zeroes as placeholders. Merge nums2 into nums1 in-place in non-decreasing order and return nums1.

## Beginner-Friendly Explanation

We start from the end of the two sorted parts because the biggest elements belong at the end of the final array. Three indices are used: i for the last valid element of nums1, j for the last element of nums2, and k for the last position of nums1 (size m+n). At each step we copy the larger of nums1[i] and nums2[j] to nums1[k] and move the corresponding pointer left. When one list is exhausted we simply copy the remaining elements of nums2 (if any) because the remaining nums1 elements are already in place. The operation is done in‑place and the modified nums1 is returned.

## Example Walkthrough

Initial: nums1=[1,2,3,0,0,0], m=3, nums2=[2,5,6], n=3
i=2 (value 3), j=2 (value 6), k=5
Step1: 6>3 → nums1[5]=6, j=1, k=4 → [1,2,3,0,0,6]
Step2: i=2 (3), j=1 (5) → 5>3 → nums1[4]=5, j=0, k=3 → [1,2,3,0,5,6]
Step3: i=2 (3), j=0 (2) → 3>2 → nums1[3]=3, i=1, k=2 → [1,2,3,3,5,6]
Step4: i=1 (2), j=0 (2) → 2<=2 → nums1[2]=2 (from nums2), j=-1, k=1 → [1,2,2,3,5,6]
Now j<0, remaining nums1 elements are already correct. Return [1,2,2,3,5,6].

## Complexity Analysis

- **Time Complexity:** O(m+n) because each element of both arrays is processed at most once.
- **Space Complexity:** O(1) extra space; the merge is performed inside nums1.

## Python Solution

```python
def solve(nums1, m, nums2, n):
    i=m-1
    j=n-1
    k=m+n-1
    while i>=0 and j>=0:
        if nums1[i]>nums2[j]:
            nums1[k]=nums1[i]
            i-=1
        else:
            nums1[k]=nums2[j]
            j-=1
        k-=1
    while j>=0:
        nums1[k]=nums2[j]
        j-=1
        k-=1
    return nums1
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3]` | `[1, 2, 2, 3, 5, 6]` | `[1, 2, 2, 3, 5, 6]` | PASS |
| 2 | Example | `[[1], 1, [], 0]` | `[1]` | `[1]` | PASS |
| 3 | Example | `[[0], 0, [1], 1]` | `[1]` | `[1]` | PASS |
| 4 | Edge Case | `[[], 0, [], 0]` | `[]` | `[]` | PASS |
| 5 | Edge Case | `[[-3, -2, 0, 0, 0], 2, [-5, -1, 2], 3]` | `[-5, -3, -2, -1, 2]` | `[-5, -3, -2, -1, 2]` | PASS |
