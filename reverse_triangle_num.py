def reverse_num_triangle(n):
    for i in range(n+1):
        for j in range(i):
            print(i-j,end=" ")
        print()
reverse_num_triangle(5)