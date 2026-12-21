class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        result=[]
        numbers=[1,2,3,4,5,6,7,8,9]
        def solve(idx,tot,subset):
            if tot==n and len(subset)==k:
                result.append(subset.copy())
                return 
            if len(subset)>k:
                return 
            for i in range(idx,10):
                subset.append(i)
                sum=tot+i
                solve(i+1,sum,subset)
                subset.pop()
        solve(1,0,[])
        return result