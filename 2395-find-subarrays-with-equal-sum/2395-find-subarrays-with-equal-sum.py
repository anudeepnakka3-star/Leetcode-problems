class Solution:
    def findSubarrays(self, nums: list[int]) -> bool:
        n=len(nums)
        l=0
        tot=0
        dici={}
        for r in range(n):
            tot+=nums[r]
            if r-l==2:
                tot-=nums[l]
                l+=1
            if r-l+1==2:
                if tot not in dici:
                    dici[tot]=1
                else:
                    return True
        return False