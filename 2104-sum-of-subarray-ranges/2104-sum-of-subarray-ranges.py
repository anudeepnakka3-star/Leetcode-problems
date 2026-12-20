class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        ans=0
        for i in range(n):
            minele=nums[i]
            maxele=nums[i]
            for j in range(i,n):
                maxele=max(nums[j],maxele)
                minele=min(nums[j],minele)
                ans+=maxele-minele
        return ans