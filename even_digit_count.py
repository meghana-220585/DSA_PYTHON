def even_digit_count(n):
    count=0
    for i in n:
        if haseven(i):
            count+=1
    return count
def haseven(n):
    count=0
    while n!=0:
        digit=n%10
        count+=1
        n=n//10
    return count%2==0
print(even_digit_count([12,345,2,6,7896]))