def invert_triangle(n):
    for i in range(n,0,-1):
        for j in range(i):
            print("*",end="")
        print()
invert_triangle(5)
