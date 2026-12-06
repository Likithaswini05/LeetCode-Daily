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
