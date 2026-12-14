def solve(*args):
    if not args:
        return 0
    height=args[0]
    n=len(height)
    if n<2:
        return 0
    left=0
    right=n-1
    max_area=0
    while left<right:
        h=min(height[left],height[right])
        area=h*(right-left)
        if area>max_area:
            max_area=area
        if height[left]<height[right]:
            left+=1
        else:
            right-=1
    return max_area
