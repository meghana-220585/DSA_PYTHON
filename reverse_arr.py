def reverse(arr,n):
        i=0
        while i<n:
            arr[i],arr[n-1]=arr[n-1],arr[i]
            i+=1
            n-=1
        return arr
ans=reverse(arr =[1,2,3,4,5],n=5)
print(ans)