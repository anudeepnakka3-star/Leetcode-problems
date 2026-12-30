class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
       
        n=len(word)
        vowels="aeiou"

        def atmost(k):
            vowels_cnt={}
            cons_cnt=0
            ans=0
            l=0
            r=0
            while r<n:
                if word[r] in vowels:
                    vowels_cnt[word[r]] = vowels_cnt.get(word[r], 0) + 1
                else:
                    cons_cnt+=1
                
                while cons_cnt>=k and len(vowels_cnt)==len(vowels):
                    if word[l] in vowels:
                        vowels_cnt[word[l]]-=1
                        if vowels_cnt[word[l]]==0:
                            del vowels_cnt[word[l]]
                    else:
                        cons_cnt-=1
                    
                    
                    l+=1
                ans+=l
                r+=1
            return ans
        return atmost(k)-atmost(k+1)