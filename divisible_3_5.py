def divisible(n):
    if n%3==0 and n%5==0:
        return True
    else:
        return False
print(divisible(15))
print(divisible(9))