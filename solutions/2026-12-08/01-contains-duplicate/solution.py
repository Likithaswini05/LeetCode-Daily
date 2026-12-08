def solve(*args):
    nums=args[0] if args else []
    seen=set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
