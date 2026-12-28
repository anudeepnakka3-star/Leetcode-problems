class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        hashmp={}
        for i in range(len(arr)):
            if arr[i] not in hashmp:
                hashmp[arr[i]]=[i]
            else:
                hashmp[arr[i]].append(i)
        sorted_dici=dict(sorted(hashmp.items()))
        result=[0]*len(arr)
        i=1
        for key,val in sorted_dici.items():
            for v in val:
                result[v]=i
            i+=1
        return result
