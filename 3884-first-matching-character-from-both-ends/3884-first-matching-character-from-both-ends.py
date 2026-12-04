class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        ans=float('inf')
        n=len(s)
        for i in range(n):
            if s[i]==s[n-i-1]:
                ans=min(ans,i)
        if ans==float('inf'):
            return -1
        return ans
        