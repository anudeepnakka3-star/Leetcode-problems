class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n=len(nums)
        first=float('-inf')
        second=float('-inf')
        for i in range(n):
            if abs(nums[i])>=first:
                second=first
                first=abs(nums[i])
            if abs(nums[i])>second and abs(nums[i])!=first:
                second=abs(nums[i])
        if second==float('-inf'):
            second=0
        return first*second*(10**5)