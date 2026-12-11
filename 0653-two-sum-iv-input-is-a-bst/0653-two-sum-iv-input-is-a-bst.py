# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        inorder=[]
        def solve(node):
            if node is None:
                return 
            solve(node.left)
            inorder.append(node.val)
            solve(node.right)
        solve(root)
        
        dici={}
        for i in range(len(inorder)):
            remaining=k-inorder[i]
            if remaining in dici:
                return True
            dici[inorder[i]]=i
        return False