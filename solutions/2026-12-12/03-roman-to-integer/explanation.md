# Roman to Integer

- **LeetCode Link:** [https://leetcode.com/problems/roman-to-integer/](https://leetcode.com/problems/roman-to-integer/)
- **Difficulty:** Easy
- **Algorithm Used:** Hash Map (One-Pass)

## Problem Description

Given a valid Roman numeral string s (using symbols I, V, X, L, C, D, M), convert it to an integer and return the value.

## Beginner-Friendly Explanation

We store the integer value of each Roman symbol in a dictionary. Scan the string from left to right. If the current symbol is smaller than the next one, it means we have a subtractive pair (e.g., IV = 5-1). In that case we add the difference and skip the next symbol. Otherwise we simply add the value of the current symbol. This single pass gives the integer value.

## Example Walkthrough

s='III'
vals={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
Initialize total=0,i=0,n=3.
Iteration1: v=vals['I']=1. Next char also 'I' (value 1) not greater, so total+=1 =>1, i=1.
Iteration2: v=1, next also 'I' not greater, total+=1 =>2, i=2.
Iteration3: v=1, no next char, total+=1 =>3, i=3.
Loop ends, return 3.

## Complexity Analysis

- **Time Complexity:** O(n) because we look at each character at most once
- **Space Complexity:** O(1) only a few integer variables and a constant‑size dictionary

## Python Solution

```python
def solve(*args):
    s=args[0] if args else ''
    vals={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    total=0
    i=0
    n=len(s)
    while i<n:
        v=vals[s[i]]
        if i+1<n and vals[s[i+1]]>v:
            total+=vals[s[i+1]]-v
            i+=2
        else:
            total+=v
            i+=1
    return total
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `["III"]` | `3` | `3` | PASS |
| 2 | Example | `["LVIII"]` | `58` | `58` | PASS |
| 3 | Example | `["MCMXCIV"]` | `1994` | `1994` | PASS |
| 4 | Edge Case | `[""]` | `0` | `0` | PASS |
| 5 | Edge Case | `["IV"]` | `4` | `4` | PASS |
| 6 | Edge Case | `["MMMCMXCIX"]` | `3999` | `3999` | PASS |
