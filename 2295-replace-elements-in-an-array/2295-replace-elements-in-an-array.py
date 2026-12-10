class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n=len(operations)
        dici={}
        for i in range(len(nums)):
            dici[nums[i]]=i
        
        for x,y in operations:
            idx=dici[x]
            del dici[x]
            dici[y]=idx
            nums[idx]=y
             
        return nums
                
        