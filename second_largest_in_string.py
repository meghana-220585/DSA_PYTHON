def second_largest_in_string(s):
    second=-1
    first=-1
    for ch in s:
        if ch.isdigit():
            n=int(ch)
            if n>first:
                second=first
                first=n
            elif n>second and n!=first:
                second=n
    return second
print(second_largest_in_string("abc132ghi"))
print(second_largest_in_string("abc1111ghi"))