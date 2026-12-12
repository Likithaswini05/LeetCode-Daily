# Longest Common Prefix

- **LeetCode Link:** [https://leetcode.com/problems/longest-common-prefix/](https://leetcode.com/problems/longest-common-prefix/)
- **Difficulty:** Easy
- **Algorithm Used:** Horizontal Scanning

## Problem Description

Write a function to find the longest common prefix string amongst an array of strings strs. If there is no common prefix, return an empty string.

## Beginner-Friendly Explanation

Start with the whole first string as a candidate prefix. Then walk through each of the remaining strings and shrink the candidate from the end until it becomes a prefix of the current string. When all strings have been processed, the candidate is the longest common prefix. If at any point the candidate becomes empty, there is no common prefix.

## Example Walkthrough

Input list: ["flower","flow","flight"]
1. prefix = "flower"
2. Compare with "flow": "flow" does not start with "flower", shrink prefix to "flowe" → still not a prefix, shrink to "flow" → now "flow" is a prefix of "flow". prefix = "flow"
3. Compare with "flight": "flight" does not start with "flow", shrink to "flo" → not a prefix, shrink to "fl" → "flight" starts with "fl". prefix = "fl"
All strings processed, result = "fl".

## Complexity Analysis

- **Time Complexity:** O(N*M) where N is number of strings and M is length of the shortest string, because each character of the shortest string may be compared at most once per other string.
- **Space Complexity:** O(1) extra space, only a few variables are used regardless of input size.

## Python Solution

```python
def solve(*args):
    strs=args[0] if args else []
    if not strs:
        return ""
    prefix=strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix=prefix[:-1]
            if not prefix:
                return ""
    return prefix
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[["flower", "flow", "flight"]]` | `"fl"` | `"fl"` | PASS |
| 2 | Example | `[["dog", "racecar", "car"]]` | `""` | `""` | PASS |
| 3 | Edge Case | `[[]]` | `""` | `""` | PASS |
| 4 | Edge Case | `[["single"]]` | `"single"` | `"single"` | PASS |
| 5 | Edge Case | `[["interview", "intermediate", "internal"]]` | `"inter"` | `"inter"` | PASS |
