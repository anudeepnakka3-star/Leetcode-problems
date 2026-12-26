class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        n=len(nums)
        maxsum=float('-inf')
        curr_max=0

        minsum=float("inf")
        curr_min=0

        for i in range(n):
            curr_max=max(nums[i],curr_max+nums[i])
            maxsum=max(maxsum,curr_max)

            curr_min=min(nums[i],curr_min+nums[i])
            minsum=min(minsum,curr_min)
        
        return max(maxsum,abs(minsum))