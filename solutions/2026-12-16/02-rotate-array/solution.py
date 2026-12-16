def solve(*args):
    nums=args[0]
    k=args[1]
    n=len(nums)
    if n==0:
        return nums
    k%=n
    nums.reverse()
    nums[:k]=reversed(nums[:k])
    nums[k:]=reversed(nums[k:])
    return nums
