class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        brackets=[""]*(n*2)
        result=[]
        def solve(idx,tot,brackets,result):
            if idx>=len(brackets):
                if tot==0:
                    result.append("".join(brackets))
                return
            if tot>len(brackets)//2:
                return 
            elif tot<0:
                return 
            
            brackets[idx]="("
            sum=tot+1
            solve(idx+1,sum,brackets,result)
            brackets[idx]=")"
            sum=tot-1
            solve(idx+1,sum,brackets,result)
        solve(0,0,brackets,result)
        return result