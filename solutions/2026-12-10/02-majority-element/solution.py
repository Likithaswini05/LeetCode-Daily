def solve(*args):
    nums=args[0]
    count=0
    candidate=None
    for num in nums:
        if count==0:
            candidate=num
            count=1
        elif num==candidate:
            count+=1
        else:
            count-=1
    return candidate
