# Plus One

- **LeetCode Link:** [https://leetcode.com/problems/plus-one/](https://leetcode.com/problems/plus-one/)
- **Difficulty:** Easy
- **Algorithm Used:** Simple Carry Propagation

## Problem Description

You are given a large integer represented as an integer array digits, where each digits[i] is the ith digit from most significant to least significant. Increment the large integer by one and return the resulting array of digits.

## Beginner-Friendly Explanation

We start by adding 1 to the least‑significant digit (the last element). If the sum is 10 we write 0 and keep a carry of 1 for the next more significant digit. We continue moving left until there is no carry left. If we finish the loop with a carry, it means the original number was all 9s, so we insert a leading 1. The list is modified in place and returned.

## Example Walkthrough

Input digits = [1,2,3]
- Start carry = 1
- i=2 (digit 3): s=3+1=4 → digits[2]=4, carry=0 → break loop
- No remaining carry, return [1,2,4]

## Complexity Analysis

- **Time Complexity:** O(n) because we may need to visit each digit once, where n is the length of the list
- **Space Complexity:** O(1) extra space; we only use a few integer variables and modify the list in place

## Python Solution

```python
def solve(*args):
    digits=args[0]
    carry=1
    for i in range(len(digits)-1,-1,-1):
        s=digits[i]+carry
        digits[i]=s%10
        carry=s//10
        if carry==0:
            break
    if carry:
        digits.insert(0,carry)
    return digits
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[1, 2, 3]]` | `[1, 2, 4]` | `[1, 2, 4]` | PASS |
| 2 | Example | `[[4, 3, 2, 1]]` | `[4, 3, 2, 2]` | `[4, 3, 2, 2]` | PASS |
| 3 | Example | `[[9]]` | `[1, 0]` | `[1, 0]` | PASS |
| 4 | Edge Case | `[[9, 9, 9]]` | `[1, 0, 0, 0]` | `[1, 0, 0, 0]` | PASS |
| 5 | Edge Case | `[[0]]` | `[1]` | `[1]` | PASS |
| 6 | Edge Case | `[[1, 9, 9]]` | `[2, 0, 0]` | `[2, 0, 0]` | PASS |
