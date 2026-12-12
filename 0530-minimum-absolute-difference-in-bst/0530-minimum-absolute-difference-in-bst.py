# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        inorder=[]
        def solve(node):
            if node==None:
                return 
            solve(node.left)
            inorder.append(node.val)
            solve(node.right)
        solve(root)
        ans=float('inf')
        for i in range(len(inorder)-1):
            ans=min(ans,abs(inorder[i]-inorder[i+1]))
        return ans
        