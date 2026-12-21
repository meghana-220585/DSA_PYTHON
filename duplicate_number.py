def duplicateNumber(nums):
    freq={}
    for i in nums:
        freq[i]=freq.get(i,0)+1
    for i in freq:
        if freq[i]>=2:
            return i
print(duplicateNumber([1,3,4,2,2]))