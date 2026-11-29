class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        n=len(nums)
        for i in range(n):
            j=str(nums[i])
            if int(j[::-1]) not in nums:
                return nums[i]
        return -1