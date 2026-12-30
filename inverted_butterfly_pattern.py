def inverted_butterfly_pattern(n):
    for i in range(n):
        for j in range(n-i):
            print("*",end=" ")
        for j in range(2*(i-1)+2):
            print(" ",end=" ")
        for j in range(n-i):
            print("*",end=" ")
        print()
    for i in range(n+1):
        for j in range(i):
            print("*",end=" ")
        for j in range(2*(n-i)):
            print(" ",end=" ")
        for j in range(i):
            print("*",end=" ")
        print()
inverted_butterfly_pattern(5)