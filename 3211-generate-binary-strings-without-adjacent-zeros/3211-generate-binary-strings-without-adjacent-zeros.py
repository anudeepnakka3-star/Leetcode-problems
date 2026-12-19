class Solution:
    def validStrings(self, n: int) -> List[str]:
        result=[]
        numbers=["1"]*n
        def solve(idx,flag,numbers,result):
            if idx>=len(numbers):
                result.append("".join(numbers))
                return
            numbers[idx]="1"
            solve(idx+1,True,numbers,result)
            if flag==True:
                numbers[idx]="0"
                solve(idx+1,False,numbers,result)
                numbers[idx]="1"
        solve(0,True,numbers,result)
        return result