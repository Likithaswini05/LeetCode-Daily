def solve(*args):
    nums=args[0]
    pos=0
    for i in range(len(nums)):
        if nums[i]!=0:
            if i!=pos:
                nums[pos],nums[i]=nums[i],0
            pos+=1
    return nums
