# Jump Game

- **LeetCode Link:** [https://leetcode.com/problems/jump-game/](https://leetcode.com/problems/jump-game/)
- **Difficulty:** Medium
- **Algorithm Used:** Greedy (Maximum Reach)

## Problem Description

You are given an integer array nums where each element represents your maximum jump length from that position. Return true if you can reach the last index from index 0, or false otherwise.

## Beginner-Friendly Explanation

We scan the array from left to right while remembering the farthest index we can reach so far. If we ever arrive at an index that is beyond this farthest reachable position, we are stuck and return false. Otherwise we update the farthest reachable index with max(farthest, i+nums[i]). When the farthest index reaches or passes the last position, the end is reachable and we return true.

## Example Walkthrough

Array: [2,3,1,1,4]\nStart far=0\n i=0, nums[0]=2 -> far=max(0,0+2)=2 (still <4)\n i=1, far=2, nums[1]=3 -> far=max(2,1+3)=4 (>=4) -> return True

## Complexity Analysis

- **Time Complexity:** O(n) because we visit each element at most once
- **Space Complexity:** O(1) only a few integer variables are used

## Python Solution

```python
def solve(*args):
    nums=args[0] if args else []
    if not nums:
        return True
    far=0
    for i,n in enumerate(nums):
        if i>far:
            return False
        far=max(far,i+n)
        if far>=len(nums)-1:
            return True
    return True
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[2, 3, 1, 1, 4]]` | `true` | `true` | PASS |
| 2 | Example | `[[3, 2, 1, 0, 4]]` | `false` | `false` | PASS |
| 3 | Edge Case | `[[]]` | `true` | `true` | PASS |
| 4 | Edge Case | `[[0]]` | `true` | `true` | PASS |
| 5 | Edge Case | `[[0, 1]]` | `false` | `false` | PASS |
| 6 | Edge Case | `[[2, 0, 0]]` | `true` | `true` | PASS |
