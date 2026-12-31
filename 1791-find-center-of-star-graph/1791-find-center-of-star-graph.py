class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n=len(edges)
        lst=[[] for _ in range(n+2)]
        for u,v in edges:
            lst[u].append(v)
            lst[v].append(u)
        for i in range(len(lst)):
            if len(lst[i])>1:
                return i