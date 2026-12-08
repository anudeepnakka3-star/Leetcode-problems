# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        queue=deque()
        queue.append((root,0))
        max_width=0
        while queue:
            _,firstidx=queue[0]
            _,lastidx=queue[-1]
            max_width=max(max_width,lastidx-firstidx+1)
            q=len(queue)
            for i in range(q):
                node,idx=queue.popleft()
                if node.left:
                    queue.append((node.left,2*idx +1))
                if node.right:
                    queue.append((node.right,2*idx +2))
        return max_width
        