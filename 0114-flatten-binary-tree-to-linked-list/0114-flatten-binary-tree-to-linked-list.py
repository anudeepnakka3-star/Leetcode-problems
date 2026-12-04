# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        prev=None
        def solve(node):
            nonlocal prev
            if node==None:
                return 
            solve(node.right)
            solve(node.left)
            node.right=prev
            node.left=None
            prev=node
        solve(root)