def solve(*args):
    s=args[0]
    t=args[1]
    if len(s)!=len(t):
        return False
    cnt=[0]*26
    for ch in s:
        cnt[ord(ch)-97]+=1
    for ch in t:
        cnt[ord(ch)-97]-=1
    for v in cnt:
        if v!=0:
            return False
    return True
