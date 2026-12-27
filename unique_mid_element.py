def isMiddleElementUnique(nums):
        mid=len(nums)//2
        mid_ele=nums[mid]
        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        for i in freq:
            if i== mid_ele and freq[i]==1:
                return True
        return False
print(isMiddleElementUnique([1,2,3,4,5]))
print(isMiddleElementUnique([1,2,3,4,3]))