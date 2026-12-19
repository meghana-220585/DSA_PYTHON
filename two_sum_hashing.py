def two_sum(nums,target):
    freq={}
    for i in range(len(nums)):
        need=target-nums[i]
        if need in freq:
            return [freq[need],i]
        freq[nums[i]]=i
print(two_sum([2,7,11,15],9))
    
