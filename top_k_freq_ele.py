def topKFrequent(nums, k):
    freq={}
    for i in nums:
        freq[i]=freq.get(i,0)+1
    freq=sorted(freq.items(),key=lambda x:x[1],reverse=True)
    return [i[0] for i in freq[:k]]
print(topKFrequent([1,1,1,2,2,3],2))