# Majority Element

- **LeetCode Link:** [https://leetcode.com/problems/majority-element/](https://leetcode.com/problems/majority-element/)
- **Difficulty:** Easy
- **Algorithm Used:** Boyer-Moore Voting Algorithm

## Problem Description

Given an array nums of size n, return the majority element. The majority element is the element that appears more than floor(n / 2) times and is guaranteed to exist.

## Beginner-Friendly Explanation

We keep a candidate for the majority element and a counter. When the counter is zero we pick the current number as the new candidate. If the next number equals the candidate we increase the counter, otherwise we decrease it. Because the majority element appears more than half the time, it will survive as the candidate at the end.

## Example Walkthrough

Input list: [3, 2, 3]
- Start: count=0, candidate=None
- num=3: count is 0 → candidate=3, count=1
- num=2: 2 != candidate(3) → count=0
- num=3: count is 0 → candidate=3, count=1
End of loop: candidate=3, which is returned as the majority element.

## Complexity Analysis

- **Time Complexity:** O(n) because we scan the list once.
- **Space Complexity:** O(1) only a few integer variables are used.

## Python Solution

```python
def solve(*args):
    nums=args[0]
    count=0
    candidate=None
    for num in nums:
        if count==0:
            candidate=num
            count=1
        elif num==candidate:
            count+=1
        else:
            count-=1
    return candidate
```

## Test Cases and Results (5 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[3, 2, 3]]` | `3` | `3` | PASS |
| 2 | Example | `[[2, 2, 1, 1, 1, 2, 2]]` | `2` | `2` | PASS |
| 3 | Edge Case | `[[1]]` | `1` | `1` | PASS |
| 4 | Edge Case | `[[-1, -1, 2]]` | `-1` | `-1` | PASS |
| 5 | Edge Case | `[[5, 5, 5, 5]]` | `5` | `5` | PASS |
