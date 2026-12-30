def fizz_buzz(n):
    if n%3==0 and n%5==0:
        return "FizzBuzz"
    elif n%3==0:
        return "Fizz"
    elif n%5==0:
        return "Buzz"
    else:
        return n
print(fizz_buzz(15))
print(fizz_buzz(9))
print(fizz_buzz(10))
print(fizz_buzz(7))