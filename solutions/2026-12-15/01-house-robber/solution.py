def solve(nums):
    if not nums:
        return 0
    prev=0
    curr=0
    for x in nums:
        prev,curr=curr,max(curr,prev+x)
    return curr
