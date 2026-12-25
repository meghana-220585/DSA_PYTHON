def findMax(arr):
        max=arr[0]
        for i in arr:
            if i>max:
                max=i
        return max
ans=findMax(arr = [1,2,3,4,5])
print(ans)