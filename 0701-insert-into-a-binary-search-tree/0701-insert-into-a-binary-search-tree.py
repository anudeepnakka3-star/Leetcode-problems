# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if root is None:
            return TreeNode(val)
        node=root
        while root:
            if val>node.val and node.right:
                node=node.right
            elif val<node.val and node.left:
                node=node.left
            else:
                break
        if val<node.val:
            node.left=TreeNode(val)
        else:
            node.right=TreeNode(val)
        return root


        