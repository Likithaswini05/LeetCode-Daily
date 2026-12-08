# Maximum Subarray

- **LeetCode Link:** [https://leetcode.com/problems/maximum-subarray/](https://leetcode.com/problems/maximum-subarray/)
- **Difficulty:** Medium
- **Algorithm Used:** Kadane's Algorithm

## Problem Description

Given an integer array nums, find the contiguous subarray with the largest sum and return that sum. The array contains at least one integer.

## Beginner-Friendly Explanation

We scan the array once, keeping the best subarray sum that ends at the current position (max_current). If extending the previous subarray would make the sum smaller than starting fresh at the current element, we start a new subarray. The largest value ever seen for max_current is the answer (max_global).

## Example Walkthrough

Input: [-2,1,-3,4,-1,2,1,-5,4]
Initialize max_current = max_global = -2.
Iterate:
 x=1: max_current = max(-2,0)+1 -> 1 (start new). max_global=1.
 x=-3: max_current = 1+(-3) = -2 (still better than -3). max_global stays 1.
 x=4: max_current = max(-2,0)+4 -> 4 (start new). max_global=4.
 x=-1: max_current = 4+(-1)=3. max_global stays 4.
 x=2: max_current = 3+2=5. max_global=5.
 x=1: max_current = 5+1=6. max_global=6.
 x=-5: max_current = 6+(-5)=1. max_global stays 6.
 x=4: max_current = 1+4=5. max_global stays 6.
End loop, return 6.

## Complexity Analysis

- **Time Complexity:** O(n) because we visit each element exactly once.
- **Space Complexity:** O(1) only a few integer variables are used regardless of input size.

## Python Solution

```python
def solve(*args):
    nums=args[0]
    max_current=nums[0]
    max_global=nums[0]
    for x in nums[1:]:
        max_current=x if max_current<0 else max_current+x
        if max_current>max_global:
            max_global=max_current
    return max_global
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[-2, 1, -3, 4, -1, 2, 1, -5, 4]]` | `6` | `6` | PASS |
| 2 | Example | `[[1]]` | `1` | `1` | PASS |
| 3 | Example | `[[5, 4, -1, 7, 8]]` | `23` | `23` | PASS |
| 4 | Edge Case | `[[-3, -2, -1]]` | `-1` | `-1` | PASS |
| 5 | Edge Case | `[[0]]` | `0` | `0` | PASS |
