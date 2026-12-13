class Solution:
    def replaceDigits(self, s: str) -> str:
        n=len(s)
        res=""
        for i in range(0,n,2):
            if i<n-1:
              res+=s[i]
              s1=ord(s[i])+int(s[i+1])
              res+=chr(s1)
            else:
                res+=s[i]
        return res