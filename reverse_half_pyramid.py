def reverse_half_pyramid(n):
    for i in range(n):
        for j in range(i):
            print(" ",end="")
        for j in range(n-i):
            print("*",end="")
        print()
reverse_half_pyramid(5)