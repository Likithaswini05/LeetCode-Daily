# Fizz Buzz

- **LeetCode Link:** [https://leetcode.com/problems/fizz-buzz/](https://leetcode.com/problems/fizz-buzz/)
- **Difficulty:** Easy
- **Algorithm Used:** Simple Iteration

## Problem Description

Given an integer n, return a 1-indexed string list answer where answer[i-1] is 'FizzBuzz' if i is divisible by 3 and 5, 'Fizz' if divisible by 3, 'Buzz' if divisible by 5, or str(i) otherwise.

## Beginner-Friendly Explanation

We loop from 1 to n and decide what string to put for each number. If the number is divisible by both 3 and 5 (i.e., 15) we add "FizzBuzz". If only divisible by 3 we add "Fizz". If only divisible by 5 we add "Buzz". Otherwise we add the number itself converted to a string. The collected strings are returned as a list.

## Example Walkthrough

n=3. Start with empty list res=[]. i=1: not divisible by 3 or 5 → append "1" → res=["1"]. i=2: same → append "2" → res=["1","2"]. i=3: divisible by 3 → append "Fizz" → res=["1","2","Fizz"]. Loop ends, return res.

## Complexity Analysis

- **Time Complexity:** O(n) because we examine each integer once.
- **Space Complexity:** O(n) for the output list (no extra auxiliary structures).

## Python Solution

```python
def solve(*args):
    n=args[0] if args else 0
    res=[]
    for i in range(1,n+1):
        if i%15==0:
            res.append('FizzBuzz')
        elif i%3==0:
            res.append('Fizz')
        elif i%5==0:
            res.append('Buzz')
        else:
            res.append(str(i))
    return res
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[3]` | `["1", "2", "Fizz"]` | `["1", "2", "Fizz"]` | PASS |
| 2 | Example | `[5]` | `["1", "2", "Fizz", "4", "Buzz"]` | `["1", "2", "Fizz", "4", "Buzz"]` | PASS |
| 3 | Example | `[15]` | `["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"]` | `["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"]` | PASS |
| 4 | Edge Case | `[0]` | `[]` | `[]` | PASS |
| 5 | Edge Case | `[-2]` | `[]` | `[]` | PASS |
