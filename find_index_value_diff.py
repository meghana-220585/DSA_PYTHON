def findIndices(nums, indexDifference, valueDifference):
        for i in range(len(nums)):
            for j in range(len(nums)):
                if abs(i-j)>=indexDifference and abs(nums[i]-nums[j])>=valueDifference:
                    return [i,j]
        return [-1,-1]
ans=findIndices(nums = [1,2,3,4,5], indexDifference = 1, valueDifference = 2)
print(ans)