def first_unique_even(nums):
    freq={}
    for i in nums:
        freq[i]=freq.get(i,0)+1
    for i in freq:
        if i%2==0 and   freq[i]==1:
            return i
    return -1
#ans=first_unique_even(nums = [3,4,2,5,4,6])
ans=first_unique_even(nums = [6,10])
print(ans)