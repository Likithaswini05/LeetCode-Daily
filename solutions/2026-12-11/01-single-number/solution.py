def solve(*args):
    nums=args[0]
    res=0
    for n in nums:
        res^=n
    return res
