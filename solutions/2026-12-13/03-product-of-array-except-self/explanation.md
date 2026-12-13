# Product of Array Except Self

- **LeetCode Link:** [https://leetcode.com/problems/product-of-array-except-self/](https://leetcode.com/problems/product-of-array-except-self/)
- **Difficulty:** Medium
- **Algorithm Used:** Prefix and Suffix Products

## Problem Description

Given an integer array nums, return an array answer such that answer[i] is equal to the product of all the elements of nums except nums[i]. Solve it without using the division operator.

## Beginner-Friendly Explanation

We build the result in two passes. In the first pass we store, for each position, the product of all numbers to its left (prefix product). In the second pass we multiply each stored value by the product of all numbers to its right (suffix product). No division is used, and we only keep a few scalar variables besides the output list.

## Example Walkthrough

Input nums = [1,2,3,4]
First pass (prefix):
 i=0: answer[0]=1, prefix=1*1=1
 i=1: answer[1]=1, prefix=1*2=2
 i=2: answer[2]=2, prefix=2*3=6
 i=3: answer[3]=6, prefix=6*4=24
Now answer = [1,1,2,6]
Second pass (suffix):
 i=3: answer[3]*=1 =>6, suffix=1*4=4
 i=2: answer[2]*=4 =>8, suffix=4*3=12
 i=1: answer[1]*=12 =>12, suffix=12*2=24
 i=0: answer[0]*=24 =>24, suffix=24*1=24
Final answer = [24,12,8,6]

## Complexity Analysis

- **Time Complexity:** O(n) because we iterate over the array twice, each O(n)
- **Space Complexity:** O(1) extra space (output list does not count)

## Python Solution

```python
def solve(*args):
    nums = args[0] if args else []
    n = len(nums)
    answer = [1]*n
    prefix = 1
    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n-1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]
    return answer
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 2, 3, 4]]` | `[24, 12, 8, 6]` | `[24, 12, 8, 6]` | PASS |
| 2 | Example | `[[-1, 1, 0, -3, 3]]` | `[0, 0, 9, 0, 0]` | `[0, 0, 9, 0, 0]` | PASS |
| 3 | Edge Case | `[[]]` | `[]` | `[]` | PASS |
| 4 | Edge Case | `[[5]]` | `[1]` | `[1]` | PASS |
| 5 | Edge Case | `[[0, 0, 0]]` | `[0, 0, 0]` | `[0, 0, 0]` | PASS |
