def solve(*args):
    digits=args[0]
    carry=1
    for i in range(len(digits)-1,-1,-1):
        s=digits[i]+carry
        digits[i]=s%10
        carry=s//10
        if carry==0:
            break
    if carry:
        digits.insert(0,carry)
    return digits
