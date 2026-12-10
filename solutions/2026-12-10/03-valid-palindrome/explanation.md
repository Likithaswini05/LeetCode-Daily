# Valid Palindrome

- **LeetCode Link:** [https://leetcode.com/problems/valid-palindrome/](https://leetcode.com/problems/valid-palindrome/)
- **Difficulty:** Easy
- **Algorithm Used:** Two Pointers

## Problem Description

Given a string s, convert all uppercase letters into lowercase letters and remove all non-alphanumeric characters. Return true if the resulting string reads the same forward and backward, otherwise return false.

## Beginner-Friendly Explanation

We first remove every character that is not a letter or digit and convert the remaining characters to lower‑case. This gives a clean string that contains only the characters we need to compare. Then we place one pointer at the start and one at the end of this cleaned list and move them towards each other, checking that the characters are the same at each step. If any pair differs, the original string cannot be a palindrome; otherwise it is.

## Example Walkthrough

Input: "A man, a plan, a canal: Panama"
1. Build filtered list:
   - Keep only alphanumeric characters and lower‑case them.
   - Result: ['a','m','a','n','a','p','l','a','n','a','c','a','n','a','l','p','a','n','a','m','a']
2. i=0, j=22 -> filtered[0]=='a', filtered[22]=='a' (match) -> i=1, j=21
3. i=1, j=21 -> 'm'=='m' (match) -> i=2, j=20
4. Continue this process; every pair matches.
5. Pointers cross (i>=j) → return True.
Thus the function returns true for the first example.

## Complexity Analysis

- **Time Complexity:** O(n) because we scan the string once to filter and then at most n/2 comparisons with the two pointers.
- **Space Complexity:** O(n) extra space for the filtered list of alphanumeric characters.

## Python Solution

```python
def solve(*args):
    s = args[0] if args else ""
    filtered = []
    for ch in s:
        if ch.isalnum():
            filtered.append(ch.lower())
    i, j = 0, len(filtered) - 1
    while i < j:
        if filtered[i] != filtered[j]:
            return False
        i += 1
        j -= 1
    return True
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `["A man, a plan, a canal: Panama"]` | `true` | `true` | PASS |
| 2 | Example | `["race a car"]` | `false` | `false` | PASS |
| 3 | Example | `[" "]` | `true` | `true` | PASS |
| 4 | Edge Case | `[""]` | `true` | `true` | PASS |
| 5 | Edge Case | `["!!!"]` | `true` | `true` | PASS |
| 6 | Edge Case | `["No lemon, no melon"]` | `true` | `true` | PASS |
