def num_triangle(n):
    for i in range(n):
        for j in range(i):
            print(i,end="")
        print()
num_triangle(5)