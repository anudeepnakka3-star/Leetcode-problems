class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        sorted_arr=sorted(set(arr))
        dici={}
        for i in range(len(sorted_arr)):
            dici[sorted_arr[i]]=i+1
        result=[]
        for num in arr:
            result.append(dici[num])
        return result
