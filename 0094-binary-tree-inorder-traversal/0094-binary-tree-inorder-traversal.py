# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        inorder=[]
        def solve(node):
            if node is None:
                return 
            solve(node.left)
            inorder.append(node.val)
            solve(node.right)
        solve(root)
        return inorder