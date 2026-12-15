# House Robber

- **LeetCode Link:** [https://leetcode.com/problems/house-robber/](https://leetcode.com/problems/house-robber/)
- **Difficulty:** Medium
- **Algorithm Used:** Dynamic Programming (O(1) space)

## Problem Description

Given an integer array nums representing the amount of money in each house along a street, return the maximum amount of money you can rob without robbing two adjacent houses.

## Beginner-Friendly Explanation

We keep two variables: `prev` is the best amount we could rob up to the house before the previous one, and `curr` is the best amount up to the previous house. For each house we decide whether to rob it (`prev + value`) or skip it (`curr`). The larger of the two becomes the new `curr`. After processing all houses, `curr` holds the maximum loot.

## Example Walkthrough

Input nums = [1,2,3,1]
Start: prev=0, curr=0
House 1 (value=1): prev,cur = 0, max(0,0+1)=1 -> prev=0, curr=1
House 2 (value=2): prev,cur = 1, max(1,0+2)=2 -> prev=1, curr=2
House 3 (value=3): prev,cur = 2, max(2,1+3)=4 -> prev=2, curr=4
House 4 (value=1): prev,cur = 4, max(4,2+1)=4 -> prev=4, curr=4
Result = 4

## Complexity Analysis

- **Time Complexity:** O(n) because we iterate once over the list
- **Space Complexity:** O(1) auxiliary space since only two integers are stored

## Python Solution

```python
def solve(nums):
    if not nums:
        return 0
    prev=0
    curr=0
    for x in nums:
        prev,curr=curr,max(curr,prev+x)
    return curr
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 2, 3, 1]]` | `4` | `4` | PASS |
| 2 | Example | `[[2, 7, 9, 3, 1]]` | `12` | `12` | PASS |
| 3 | Edge Case | `[[]]` | `0` | `0` | PASS |
| 4 | Edge Case | `[[5]]` | `5` | `5` | PASS |
| 5 | Edge Case | `[[0, 0, 0, 0]]` | `0` | `0` | PASS |
