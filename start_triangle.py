def star_triangle(n):
    for i in range(n):
        for j in range(i+1):
            print("*",end="")
        print()
star_triangle(5)