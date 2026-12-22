class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        freq={}
        for ch in s:
            if ch not in freq:
                freq[ch]=1
            else:
                freq[ch]+=1
        d=len(freq)
        if d<=k:
            return 0
        sorted_freq=dict(sorted(freq.items(),key=lambda item:item[1]))  
        if  d>k:
            ans=0
            val=list(sorted_freq.values())
            for i in range(d-k):
                ans+=val[i]
            return ans
        