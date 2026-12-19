def remove_zeros_end(nums):
    i=0
    for j in range(len(nums)):
        if nums[j]!=0:
            nums[i]=nums[j]
            i+=1
    for k in range(i,len(nums)):
        nums[k]=0
    return nums
print(remove_zeros_end([1,0,2,0,3]))
print(remove_zeros_end([0,0,1,2,0,3,0]))