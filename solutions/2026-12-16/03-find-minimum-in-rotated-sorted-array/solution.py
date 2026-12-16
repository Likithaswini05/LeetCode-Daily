def solve(*args):
    nums=args[0] if args else []
    if not nums:
        return None
    lo=0
    hi=len(nums)-1
    while lo<hi:
        mid=(lo+hi)//2
        if nums[mid]>nums[hi]:
            lo=mid+1
        else:
            hi=mid
    return nums[lo]
