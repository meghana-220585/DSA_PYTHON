def findDuplicates(nums):
        # Your code goes here
        freq={}
        ans=[]
        for i in nums:
            freq[i]=freq.get(i,0)+1
            if freq[i]>1:
                ans.append(i)
        return ans
print(findDuplicates([4,3,2,7,8,2,3,1]))
print(findDuplicates([1,1,2]))