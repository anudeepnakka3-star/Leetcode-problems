class Solution:
    def firstUniqChar(self, s: str) -> int:
        ans=float('inf')
        dici={}
        for i in range(len(s)):
            if s[i] not in dici:
                dici[s[i]]=[i]
            else:
                dici[s[i]].append(i)
        for key,val in dici.items():
            if len(val)==1:
                ans=min(ans,val[0])
        return -1 if ans==float('inf') else ans