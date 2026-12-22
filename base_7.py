def base7(num):
    if num<0:
        sign="-"
    else:
        sign=""
    num=abs(num)
    res=""
    while num!=0:
        rem=num%7
        res+=str(rem)
        num=num//7
    res=res[::-1]
    res=sign+res
    return int(res)
print(base7(100))
print(base7(-7))