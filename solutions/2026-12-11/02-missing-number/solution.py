def solve(*args):
    nums=args[0]
    n=len(nums)
    expected=n*(n+1)//2
    actual=sum(nums)
    return expected-actual
