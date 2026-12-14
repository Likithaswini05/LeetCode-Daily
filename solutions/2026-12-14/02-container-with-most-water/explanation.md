# Container With Most Water

- **LeetCode Link:** [https://leetcode.com/problems/container-with-most-water/](https://leetcode.com/problems/container-with-most-water/)
- **Difficulty:** Medium
- **Algorithm Used:** Two Pointers

## Problem Description

You are given an integer array height of length n representing vertical lines at positions 0 to n-1. Find two lines that together with the x-axis form a container holding the most water, and return the maximum amount of water.

## Beginner-Friendly Explanation

We start with the widest possible container (the first and last lines). The amount of water is limited by the shorter line, so we move the pointer at the shorter side inward hoping to find a taller line that could increase the area. We repeat until the pointers meet, keeping the biggest area seen.

## Example Walkthrough

height=[1,8,6,2,5,4,8,3,7]
left=0,right=8,area=min(1,7)*8=8 -> max=8, left moves (1<7)
left=1,right=8,area=min(8,7)*7=49 -> max=49, right moves (8>7)
left=1,right=7,area=min(8,3)*6=18 -> max stays 49, right moves
left=1,right=6,area=min(8,8)*5=40 -> max stays 49, right moves
left=1,right=5,area=min(8,4)*4=16 -> max stays 49, right moves
left=1,right=4,area=min(8,5)*3=15 -> max stays 49, right moves
left=1,right=3,area=min(8,2)*2=4 -> max stays 49, right moves
left=1,right=2,area=min(8,6)*1=6 -> max stays 49, right moves
loop ends, return 49

## Complexity Analysis

- **Time Complexity:** O(n) because each pointer moves at most n steps
- **Space Complexity:** O(1) only a few integer variables are used

## Python Solution

```python
def solve(*args):
    if not args:
        return 0
    height=args[0]
    n=len(height)
    if n<2:
        return 0
    left=0
    right=n-1
    max_area=0
    while left<right:
        h=min(height[left],height[right])
        area=h*(right-left)
        if area>max_area:
            max_area=area
        if height[left]<height[right]:
            left+=1
        else:
            right-=1
    return max_area
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 8, 6, 2, 5, 4, 8, 3, 7]]` | `49` | `49` | PASS |
| 2 | Example | `[[1, 1]]` | `1` | `1` | PASS |
| 3 | Edge Case | `[[]]` | `0` | `0` | PASS |
| 4 | Edge Case | `[[5]]` | `0` | `0` | PASS |
| 5 | Edge Case | `[[1, 2, 1]]` | `2` | `2` | PASS |
