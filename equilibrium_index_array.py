def equilibriumIndex(nums):
    # Your code goes here
    total=0
    for i in nums:
        total+=i
    left=0
    for i in range(len(nums)):
        right=total-left-nums[i]
        if left==right:
            return i
        else:
            left+=nums[i]
    return -1
print(equilibriumIndex([-7, 1, 5, 2, -4, 3, 0]))