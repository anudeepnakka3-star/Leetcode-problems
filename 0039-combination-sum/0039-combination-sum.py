class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result=[]
        def solve(idx,tot,subset):
            if tot==target:
                result.append(subset.copy())
                return
            elif  tot>target:
                return
            if idx>=len(candidates):
                return 
            
            subset.append(candidates[idx])
            sum=tot+candidates[idx]
            solve(idx,sum,subset)
            e=subset.pop()
            sum=sum-e
            solve(idx+1,sum,subset)
        solve(0,0,[])
        return result