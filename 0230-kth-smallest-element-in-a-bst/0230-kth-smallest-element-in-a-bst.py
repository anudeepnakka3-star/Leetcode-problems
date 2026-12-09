# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        """
        result=[]
        def inorder(node):
            if node==None:
                return 
            inorder(node.left)
            result.append(node.val)
            inorder(node.right)
        inorder(root)
        return result[k-1]
        """
        self.count=0
        self.ans=0
        def helper(root):
            if root is None:
                return 
            helper(root.left)
            self.count+=1

            if self.count==k:
                self.ans=root.val
                return 
            if self.count<k:
                helper(root.right)
        helper(root)
        return self.ans
        