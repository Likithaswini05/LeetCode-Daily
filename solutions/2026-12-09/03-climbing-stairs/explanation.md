# Climbing Stairs

- **LeetCode Link:** [https://leetcode.com/problems/climbing-stairs/](https://leetcode.com/problems/climbing-stairs/)
- **Difficulty:** Easy
- **Algorithm Used:** Iterative Dynamic Programming (Fibonacci)

## Problem Description

You are climbing a staircase with n steps. Each time you can climb 1 or 2 steps. Return the number of distinct ways to reach the top.

## Beginner-Friendly Explanation

The number of ways to reach step i is the sum of ways to reach step i‑1 (a single step) and step i‑2 (a double step). This forms the Fibonacci sequence. Starting with ways[0]=1 (empty climb) and ways[1]=1, we iteratively compute the next value using only two variables, so we get the answer for n in linear time.

## Example Walkthrough

For n=2: start a=1 (ways for step 0), b=1 (ways for step 1). Loop runs once (i=2): a,b = b, a+b => a=1, b=2. Loop ends, return b which is 2. Thus there are 2 ways: [1+1] and [2].

## Complexity Analysis

- **Time Complexity:** O(n) because we iterate once from 2 to n.
- **Space Complexity:** O(1) only two integer variables are used regardless of n.

## Python Solution

```python
def solve(*args):
    n=args[0] if args else 0
    if n<=1:
        return 1
    a,b=1,1
    for _ in range(2,n+1):
        a,b=b,a+b
    return b
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[2]` | `2` | `2` | PASS |
| 2 | Example | `[3]` | `3` | `3` | PASS |
| 3 | Example | `[5]` | `8` | `8` | PASS |
| 4 | Edge Case | `[0]` | `1` | `1` | PASS |
| 5 | Edge Case | `[1]` | `1` | `1` | PASS |
