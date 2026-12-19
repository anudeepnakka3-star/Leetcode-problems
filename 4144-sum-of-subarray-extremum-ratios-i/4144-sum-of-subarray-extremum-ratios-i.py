class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        n=len(nums)
        ans=0
        for i in range(n):
            for j in range(i,n):
                minval=min(nums[i:j+1])
                maxval=max(nums[i:j+1])
                ans+=maxval/minval
        return ans