class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        n=len(bulbs)
        dici={}
        for i in range(n):
            if bulbs[i] not in dici:
                dici[bulbs[i]]=1
            else:
                dici[bulbs[i]]+=1
        ans=[]
        for key,val in dici.items():
            if val%2!=0:
                ans.append(key)
        return sorted(ans)