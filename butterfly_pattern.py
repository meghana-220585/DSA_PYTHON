def butterfly_pattern(n):
    for i in range(n+1):
        for j in range(i):
            print("*",end=" ")
        for j in range(2*(n-i)):
            print(" ",end=" ")
        for j in range(i):
            print("*",end=" ")
        print()
    for i in range(n-1,-1,-1):
        for j in range(i):
            print("*",end=" ")
        for j in range(2*(n-i)):
            print(" ",end=" ")
        for j in range(i):
            print("*",end=" ")
        print()
butterfly_pattern(3)
butterfly_pattern(5)