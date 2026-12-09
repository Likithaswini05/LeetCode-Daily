def solve(*args):
    n=args[0] if args else 0
    if n<=1:
        return 1
    a,b=1,1
    for _ in range(2,n+1):
        a,b=b,a+b
    return b
