# Merge Intervals

- **LeetCode Link:** [https://leetcode.com/problems/merge-intervals/](https://leetcode.com/problems/merge-intervals/)
- **Difficulty:** Medium
- **Algorithm Used:** Sorting + Linear Scan

## Problem Description

Given an array of intervals where intervals[i] = [start_i, end_i], merge all overlapping intervals and return an array of the non-overlapping intervals that cover all the intervals in the input.

## Beginner-Friendly Explanation

First sort all intervals by their start time. Then walk through the sorted list keeping the current merged interval. If the next interval starts before or exactly when the current one ends, they overlap and we extend the current interval's end if needed. Otherwise, the current interval is finished and we start a new one. At the end we output all merged intervals.

## Example Walkthrough

Input: [[1,3],[2,6],[8,10],[15,18]]
1. Sort -> [[1,3],[2,6],[8,10],[15,18]] (already sorted).
2. Initialize cur_start=1, cur_end=3.
3. Next [2,6]: 2<=3 so overlap, set cur_end=max(3,6)=6.
4. Next [8,10]: 8>6 no overlap, append [1,6] to result, set cur_start=8, cur_end=10.
5. Next [15,18]: 15>10 no overlap, append [8,10], set cur_start=15, cur_end=18.
6. Loop ends, append last interval [15,18].
Result: [[1,6],[8,10],[15,18]]

## Complexity Analysis

- **Time Complexity:** O(n log n) because of the initial sort, where n is the number of intervals.
- **Space Complexity:** O(n) for the output list (ignoring the input), plus O(n) temporary space for sorting.

## Python Solution

```python
def solve(*args):
    intervals=args[0] if args else []
    if not intervals:
        return []
    # sort by start (default tuple ordering works)
    intervals=sorted(intervals)
    merged=[]
    cur_start,cur_end=intervals[0]
    for s,e in intervals[1:]:
        if s<=cur_end:  # overlap
            if e>cur_end:
                cur_end=e
        else:
            merged.append([cur_start,cur_end])
            cur_start,cur_end=s,e
    merged.append([cur_start,cur_end])
    return merged
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `[[[1, 3], [2, 6], [8, 10], [15, 18]]]` | `[[1, 6], [8, 10], [15, 18]]` | `[[1, 6], [8, 10], [15, 18]]` | PASS |
| 2 | Example | `[[[1, 4], [4, 5]]]` | `[[1, 5]]` | `[[1, 5]]` | PASS |
| 3 | Edge Case | `[[]]` | `[]` | `[]` | PASS |
| 4 | Edge Case | `[[[5, 7]]]` | `[[5, 7]]` | `[[5, 7]]` | PASS |
| 5 | Edge Case | `[[[-10, -5], [-6, -1], [0, 2], [1, 3]]]` | `[[-10, -1], [0, 3]]` | `[[-10, -1], [0, 3]]` | PASS |
| 6 | Edge Case | `[[[1, 5], [2, 3], [4, 8]]]` | `[[1, 8]]` | `[[1, 8]]` | PASS |
