# Valid Anagram

- **LeetCode Link:** [https://leetcode.com/problems/valid-anagram/](https://leetcode.com/problems/valid-anagram/)
- **Difficulty:** Easy
- **Algorithm Used:** Array Counting (26 letters)

## Problem Description

Given two strings s and t, return true if t is an anagram of s, otherwise false. The strings contain lowercase English letters.

## Beginner-Friendly Explanation

We count how many times each letter appears in s and subtract the count for t. If all counts end up zero, the strings have exactly the same letters, so t is an anagram of s.

## Example Walkthrough

s='anagram', t='nagaram'
cnt initially [0]*26
After processing s: counts for a=3, n=1, g=1, r=1, m=1 (others 0)
After processing t: subtract same amounts, all entries return to 0
Final check finds all zeros → return True

## Complexity Analysis

- **Time Complexity:** O(n) where n is length of the strings because we scan each string once.
- **Space Complexity:** O(1) because the count array has fixed size 26 regardless of input size.

## Python Solution

```python
def solve(*args):
    s=args[0]
    t=args[1]
    if len(s)!=len(t):
        return False
    cnt=[0]*26
    for ch in s:
        cnt[ord(ch)-97]+=1
    for ch in t:
        cnt[ord(ch)-97]-=1
    for v in cnt:
        if v!=0:
            return False
    return True
```

## Test Cases and Results (4 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `["anagram", "nagaram"]` | `true` | `true` | PASS |
| 2 | Example | `["rat", "car"]` | `false` | `false` | PASS |
| 3 | Edge Case | `["", ""]` | `true` | `true` | PASS |
| 4 | Edge Case | `["a", ""]` | `false` | `false` | PASS |
