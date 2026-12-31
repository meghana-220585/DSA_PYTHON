def highest_altitude(gain):
    cur=0
    high=0
    for i in gain:
        cur+=i
        high=max(high,cur)
    return high
print(highest_altitude([-5,1,5,0,-7]))
print(highest_altitude([-4,-3,-2,-1,4,3,2]))