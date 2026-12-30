class Solution:
    def findLucky(self, arr: list[int]) -> int:
        freq={}
        for i in arr:
            freq[i]=freq.get(i,0)+1
        best=-1
        for i in freq:
            if freq[i]==i:
                if i>best:
                    best=i
        return best
s=Solution()
print(s.findLucky([1,2,3,3,3]))