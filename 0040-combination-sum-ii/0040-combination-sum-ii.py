class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
    
        result=[]
        def solve(idx,tot,subset):
            
            if tot==0:
                
                result.append(subset.copy())
                return 
            elif tot<0:
                return 
            if idx>=len(candidates):
                return
            for i in range(idx,len(candidates)):
                if i>idx and candidates[i]==candidates[i-1]:
                    continue
                

                subset.append(candidates[i])
                sum=tot-candidates[i]
                solve(i+1,sum,subset)
                subset.pop() 
            
        solve(0,target,[])
        return result