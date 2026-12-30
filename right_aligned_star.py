def right_aligned_star(n):
    for i in range(n):
        for j in range(n-i):
            print(" ",end="")
        for j in range(i+1):
            print("*",end="")
        print()
right_aligned_star(5)