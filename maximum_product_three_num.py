def maximum_product_three(nums):
    nums.sort()
    #return nums[-1]*nums[-2]*nums[-3]
    p1=nums[-1]*nums[-2]*nums[-3]
    p2=nums[0]*nums[1]*nums[-1]
    return max(p1,p2)
print(maximum_product_three([1,2,3,4]))
print(maximum_product_three([-100,-98,-1,2,3,4]))