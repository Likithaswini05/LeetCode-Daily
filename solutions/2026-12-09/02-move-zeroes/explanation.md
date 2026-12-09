# Move Zeroes

- **LeetCode Link:** [https://leetcode.com/problems/move-zeroes/](https://leetcode.com/problems/move-zeroes/)
- **Difficulty:** Easy
- **Algorithm Used:** Two Pointers

## Problem Description

Given an integer array nums, move all zeroes to the end while keeping the relative order of non-zero elements. Modify the list in-place and return the resulting list.

## Beginner-Friendly Explanation

We keep a pointer pos for the next place a non‑zero should occupy. Scan the array; when a non‑zero is found, move it to pos (swap with a zero if needed) and increment pos. After the scan all non‑zeros stay in original order at the front and the rest are zeros.

## Example Walkthrough

Start nums=[0,1,0,3,12], pos=0.
 i=0, nums[0]=0 → nothing.
 i=1, nums[1]=1≠0 → swap nums[0] and nums[1] → [1,0,0,3,12], pos=1.
 i=2, nums[2]=0 → nothing.
 i=3, nums[3]=3≠0 → swap nums[1] and nums[3] → [1,3,0,0,12], pos=2.
 i=4, nums[4]=12≠0 → swap nums[2] and nums[4] → [1,3,12,0,0], pos=3.
 End result=[1,3,12,0,0].

## Complexity Analysis

- **Time Complexity:** O(n) because we traverse the list once.
- **Space Complexity:** O(1) extra space, only a few integer variables are used.

## Python Solution

```python
def solve(*args):
    nums=args[0]
    pos=0
    for i in range(len(nums)):
        if nums[i]!=0:
            if i!=pos:
                nums[pos],nums[i]=nums[i],0
            pos+=1
    return nums
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[0, 1, 0, 3, 12]]` | `[1, 3, 12, 0, 0]` | `[1, 3, 12, 0, 0]` | PASS |
| 2 | Example | `[[0]]` | `[0]` | `[0]` | PASS |
| 3 | Edge Case | `[[]]` | `[]` | `[]` | PASS |
| 4 | Edge Case | `[[1, 2, 3]]` | `[1, 2, 3]` | `[1, 2, 3]` | PASS |
| 5 | Edge Case | `[[0, 0, 0, 1]]` | `[1, 0, 0, 0]` | `[1, 0, 0, 0]` | PASS |
