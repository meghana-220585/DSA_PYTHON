def largest_3_nums(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
print(largest_3_nums(10,20,30))