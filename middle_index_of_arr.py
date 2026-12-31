def middle_index_of_arr(arr):
    total=0
    for i in arr:
        total+=i
    left=0
    for i in range(len(arr)):
        right=total-left-arr[i]
        if left==right:
            return i
        else:
            left+=arr[i]
    return -1
print(middle_index_of_arr([2,3,-1,8,4]))