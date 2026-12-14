# Longest Substring Without Repeating Characters

- **LeetCode Link:** [https://leetcode.com/problems/longest-substring-without-repeating-characters/](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
- **Difficulty:** Medium
- **Algorithm Used:** Sliding Window with Hash Map

## Problem Description

Given a string s, find the length of the longest substring without duplicate characters.

## Beginner-Friendly Explanation

We keep a moving window [left, right] that always contains unique characters. A dictionary stores the latest index of each character. When we see a repeated character inside the window, we move left just after its previous occurrence. After each step we update the longest length seen.

## Example Walkthrough

For s = "abcabcbb":
- start left=0, max_len=0, char_index={}
- right=0, ch='a': not seen, store {'a':0}, cur_len=1, max_len=1
- right=1, ch='b': store {'b':1}, cur_len=2, max_len=2
- right=2, ch='c': store {'c':2}, cur_len=3, max_len=3
- right=3, ch='a': 'a' seen at 0 >= left, move left to 1, update 'a':3, cur_len=3 (indices 1-3), max_len stays 3
- right=4, ch='b': seen at 1 >= left, left=2, update 'b':4, cur_len=3, max_len=3
- right=5, ch='c': seen at 2 >= left, left=3, update 'c':5, cur_len=3
- right=6, ch='b': seen at 4 >= left, left=5, update 'b':6, cur_len=2
- right=7, ch='b': seen at 6 >= left, left=7, update 'b':7, cur_len=1
Result max_len = 3.

## Complexity Analysis

- **Time Complexity:** O(n) because each character is processed at most twice (once by right pointer, once by left pointer).
- **Space Complexity:** O(min(n, m)) where m is size of character set, because we store at most one index per distinct character.

## Python Solution

```python
def solve(*args):
    s = args[0] if args else ""
    left = 0
    max_len = 0
    char_index = {}
    for right, ch in enumerate(s):
        if ch in char_index and char_index[ch] >= left:
            left = char_index[ch] + 1
        char_index[ch] = right
        cur_len = right - left + 1
        if cur_len > max_len:
            max_len = cur_len
    return max_len
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `["abcabcbb"]` | `3` | `3` | PASS |
| 2 | Example | `["bbbbb"]` | `1` | `1` | PASS |
| 3 | Example | `["pwwkew"]` | `3` | `3` | PASS |
| 4 | Edge Case | `[""]` | `0` | `0` | PASS |
| 5 | Edge Case | `["a"]` | `1` | `1` | PASS |
| 6 | Edge Case | `["dvdf"]` | `3` | `3` | PASS |
