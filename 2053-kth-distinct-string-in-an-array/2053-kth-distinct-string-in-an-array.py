class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dici={}
        n=len(arr)
        for i in range(n):
            if arr[i] not in dici:
                dici[arr[i]]=1
            else:
                dici[arr[i]]+=1
        cnt=1
        for key,val in dici.items():
            if val==1:
                if cnt==k:
                    return key
                cnt+=1
        return ""