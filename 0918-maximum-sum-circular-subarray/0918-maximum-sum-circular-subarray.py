class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        n=len(nums)
        total=0
        currmax=0
        maxsum=float('-inf')

        currmin=0
        minsum=float('inf')
        for i in range(n):
            total+=nums[i]

            currmax=max(nums[i],currmax+nums[i])
            maxsum=max(maxsum,currmax)

            currmin=min(nums[i],currmin+nums[i])
            minsum=min(minsum,currmin)

        if maxsum<0:
            return maxsum
        else:
            return max(maxsum,total-minsum)
