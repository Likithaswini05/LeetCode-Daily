# Coin Change

- **LeetCode Link:** [https://leetcode.com/problems/coin-change/](https://leetcode.com/problems/coin-change/)
- **Difficulty:** Medium
- **Algorithm Used:** Dynamic Programming (Bottom‑Up)

## Problem Description

You are given an integer array coins representing coin denominations and an integer amount representing a total amount of money. Return the fewest number of coins needed to make up that amount, or -1 if it cannot be made.

## Beginner-Friendly Explanation

We build a table dp where dp[x] is the minimum number of coins needed to make amount x. Start with dp[0]=0 (zero coins for zero amount) and initialise all other entries with a value larger than any possible answer (amount+1). For each amount from 1 to the target we try every coin: if the coin value does not exceed the current amount, we can form the amount by using that coin plus the best way to form the remainder (dp[i‑coin]). We keep the smallest count found. After filling the table, if dp[amount] is still larger than amount we know the amount cannot be formed, so we return -1; otherwise we return dp[amount].

## Example Walkthrough

coins=[1,2,5], amount=11
dp initially: [0,12,12,12,12,12,12,12,12,12,12,12]
 i=1: try 1 -> dp[1]=dp[0]+1=1; 2,5 too big. dp[1]=1
 i=2: try 1 -> dp[2]=dp[1]+1=2; try 2 -> dp[2]=min(2,dp[0]+1=1)=1. dp[2]=1
 i=3: 1 -> dp[3]=dp[2]+1=2; 2 -> dp[3]=min(2,dp[1]+1=2)=2. dp[3]=2
 i=4: 1 -> dp[4]=dp[3]+1=3; 2 -> dp[4]=min(3,dp[2]+1=2)=2. dp[4]=2
 i=5: 1 -> dp[5]=dp[4]+1=3; 2 -> dp[5]=min(3,dp[3]+1=3)=3; 5 -> dp[5]=min(3,dp[0]+1=1)=1. dp[5]=1
 ... continue up to i=11
 final dp[11]=3 (5+5+1), so answer is 3.

## Complexity Analysis

- **Time Complexity:** O(amount * n) where n is number of coin types, because we iterate over each amount and for each amount scan all coins.
- **Space Complexity:** O(amount) for the dp table storing one integer per amount.

## Python Solution

```python
def solve(coins, amount):
    dp=[amount+1]*(amount+1)
    dp[0]=0
    for i in range(1, amount+1):
        for c in coins:
            if c<=i:
                if dp[i-c]+1<dp[i]:
                    dp[i]=dp[i-c]+1
    return dp[amount] if dp[amount]!=amount+1 else -1
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 2, 5], 11]` | `3` | `3` | PASS |
| 2 | Example | `[[2], 3]` | `-1` | `-1` | PASS |
| 3 | Example | `[[1], 0]` | `0` | `0` | PASS |
| 4 | Edge Case | `[[], 0]` | `0` | `0` | PASS |
| 5 | Edge Case | `[[], 5]` | `-1` | `-1` | PASS |
| 6 | Edge Case | `[[1, 3, 4], 6]` | `2` | `2` | PASS |
