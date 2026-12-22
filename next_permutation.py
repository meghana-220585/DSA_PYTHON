nums=[3,2,1]
ind=-1
for i in range(len(nums)-2,0,-1):
    if nums[i]>nums[i+1]:
        ind=i
        break
for i in range(len(nums)-1,ind,-1):
    if nums[i]>nums[ind]:
        nums[i],nums[ind]=nums[ind],nums[i]
        break
nums[ind+1:]=nums[ind+1:][::-1]
print(nums)