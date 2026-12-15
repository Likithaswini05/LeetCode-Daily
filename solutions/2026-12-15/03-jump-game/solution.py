def solve(*args):
    nums=args[0] if args else []
    if not nums:
        return True
    far=0
    for i,n in enumerate(nums):
        if i>far:
            return False
        far=max(far,i+n)
        if far>=len(nums)-1:
            return True
    return True
