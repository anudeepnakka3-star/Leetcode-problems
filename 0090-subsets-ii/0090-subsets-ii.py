class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        result=[]
        nums.sort()
        def solve(idx,subset):
            if idx>=len(nums):
                if subset not in result:
                    result.append(subset.copy())
                return 
            subset.append(nums[idx])
            solve(idx+1,subset)
            subset.pop()
            solve(idx+1,subset)
        solve(0,[])
        return result