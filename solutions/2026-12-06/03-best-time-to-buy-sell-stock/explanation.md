# Best Time to Buy and Sell Stock

- **LeetCode Link:** [https://leetcode.com/problems/best-time-to-buy-and-sell-stock/](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
- **Difficulty:** Easy
- **Algorithm Used:** One-Pass Minimum Tracking

## Problem Description

Given prices where prices[i] is the price of a stock on day i, choose one day to buy and a later day to sell. Return the maximum profit. If no profit is possible, return 0.

## Beginner-Friendly Explanation

We walk through the price list once, remembering the cheapest price seen so far (min_price). For each new price we compute the profit if we bought at min_price and sold today (p-min_price). If this profit is larger than any profit we have recorded, we update max_profit. At the end max_profit is the best possible profit, or 0 if no profit is possible.

## Example Walkthrough

prices=[7,1,5,3,6,4]
min_price=inf, max_profit=0
Day0 p=7: min_price=7
Day1 p=1: min_price=1
Day2 p=5: profit=5-1=4 >0 => max_profit=4
Day3 p=3: profit=3-1=2 <=4 => no change
Day4 p=6: profit=6-1=5 >4 => max_profit=5
Day5 p=4: profit=4-1=3 <=5 => no change
Return 5

## Complexity Analysis

- **Time Complexity:** O(n) because we examine each price once
- **Space Complexity:** O(1) only a few scalar variables are used

## Python Solution

```python
def solve(prices):
    min_price=10**9
    max_profit=0
    for p in prices:
        if p<min_price:
            min_price=p
        elif p-min_price>max_profit:
            max_profit=p-min_price
    return max_profit
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[7, 1, 5, 3, 6, 4]]` | `5` | `5` | PASS |
| 2 | Example | `[[7, 6, 4, 3, 1]]` | `0` | `0` | PASS |
| 3 | Edge Case | `[[]]` | `0` | `0` | PASS |
| 4 | Edge Case | `[[5]]` | `0` | `0` | PASS |
| 5 | Edge Case | `[[2, 2, 2, 2]]` | `0` | `0` | PASS |
