def floyd_triangle(n):
    count=0
    for i in range(n):
        for j in range(i):
            count+=1
            print(count,end="")
        print()
floyd_triangle(5)