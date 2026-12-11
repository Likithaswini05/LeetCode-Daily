# Missing Number

- **LeetCode Link:** [https://leetcode.com/problems/missing-number/](https://leetcode.com/problems/missing-number/)
- **Difficulty:** Easy
- **Algorithm Used:** Arithmetic Sum

## Problem Description

Given an array nums containing n distinct numbers in the range [0, n], return the only number in the range that is missing from the array.

## Beginner-Friendly Explanation

We know the numbers should be exactly the integers 0,1,…,n where n is the length of the given array. The sum of this complete range is n*(n+1)/2. By subtracting the sum of the elements we actually have, the difference is the missing number.

## Example Walkthrough

For the first example nums=[3,0,1]:
- n = len(nums) = 3
- expected = 3*4//2 = 6 (sum of 0+1+2+3)
- actual = sum([3,0,1]) = 4
- missing = expected - actual = 6-4 = 2, which is returned.

## Complexity Analysis

- **Time Complexity:** O(n) because we iterate once to compute the sum.
- **Space Complexity:** O(1) extra space, only a few integer variables are used.

## Python Solution

```python
def solve(*args):
    nums=args[0]
    n=len(nums)
    expected=n*(n+1)//2
    actual=sum(nums)
    return expected-actual
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[3, 0, 1]]` | `2` | `2` | PASS |
| 2 | Example | `[[0, 1]]` | `2` | `2` | PASS |
| 3 | Example | `[[9, 6, 4, 2, 3, 5, 7, 0, 1]]` | `8` | `8` | PASS |
| 4 | Edge Case | `[[]]` | `0` | `0` | PASS |
| 5 | Edge Case | `[[0]]` | `1` | `1` | PASS |
| 6 | Edge Case | `[[1]]` | `0` | `0` | PASS |
