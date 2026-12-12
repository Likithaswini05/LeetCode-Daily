def solve(*args):
    s=args[0] if args else ''
    vals={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    total=0
    i=0
    n=len(s)
    while i<n:
        v=vals[s[i]]
        if i+1<n and vals[s[i+1]]>v:
            total+=vals[s[i+1]]-v
            i+=2
        else:
            total+=v
            i+=1
    return total
