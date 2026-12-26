def diagonal_sum(arr):
    sum=0
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if i==j:
                sum+=arr[i][j]
    return sum  
arr=[[1,2,3],[4,5,6],[7,8,9]]
print(diagonal_sum(arr))