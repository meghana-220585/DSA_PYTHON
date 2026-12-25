def getMiniDistance(arr,target,start):
    mini=len(arr)
    for i in range(len(arr)):
        if arr[i]==target:
            if abs(i-start)<mini:
                mini=abs(i-start)
    return mini
ans=getMiniDistance(arr = [1,2,3,4,5],target = 5,start = 3)
ans=getMiniDistance(arr = [1,1,1,1,1,1,1,1,1,1],target = 1,start = 0)
print(ans)