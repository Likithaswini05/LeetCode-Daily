# Valid Parentheses

- **LeetCode Link:** [https://leetcode.com/problems/valid-parentheses/](https://leetcode.com/problems/valid-parentheses/)
- **Difficulty:** Easy
- **Algorithm Used:** Stack (One-Pass)

## Problem Description

Given a string containing only the characters ()[]{} determine whether the brackets are valid. Every opening bracket must be closed by the same type and in the correct order.

## Beginner-Friendly Explanation

We scan the string once, pushing every opening bracket onto a stack. When we see a closing bracket we check the top of the stack: it must be the matching opening bracket. If it matches we pop the stack, otherwise the string is invalid. At the end the stack must be empty for the string to be valid.

## Example Walkthrough

Input "()":
- start, stack=[]
- ch='(' is opening → push → stack=['(']
- ch=')' is closing → top of stack is '(' which matches → pop → stack=[]
- end of string, stack empty → return True

## Complexity Analysis

- **Time Complexity:** O(n) because each character is processed once
- **Space Complexity:** O(n) in the worst case when all characters are opening brackets

## Python Solution

```python
def solve(*args):
    s=args[0] if args else ''
    stack=[]
    pairs={')':'(','}':'{',']':'['}
    for ch in s:
        if ch in ('(','{','['):
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack[-1]!=pairs[ch]:
                return False
            stack.pop()
    return not stack
```

## Test Cases and Results (6 passed)

| # | Type | Input | Expected | Actual | Status |
| --- | --- | --- | --- | --- | --- |
| 1 | Example | `["()"]` | `true` | `true` | PASS |
| 2 | Example | `["()[]{}"]` | `true` | `true` | PASS |
| 3 | Example | `["(]"]` | `false` | `false` | PASS |
| 4 | Edge Case | `[""]` | `true` | `true` | PASS |
| 5 | Edge Case | `["("]` | `false` | `false` | PASS |
| 6 | Edge Case | `["([{}])"]` | `true` | `true` | PASS |
