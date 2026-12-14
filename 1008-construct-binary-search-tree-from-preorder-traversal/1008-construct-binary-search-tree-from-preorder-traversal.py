# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        """
        inorder=sorted(preorder)
        hashmp={}
        for i in range(len(inorder)):
            hashmp[inorder[i]]=i
        pre_idx=0
        def build(left,right):
            nonlocal pre_idx
            if left>right:
                return None
            root_val=preorder[pre_idx]
            pre_idx+=1
            root=TreeNode(root_val)
            mid=hashmp[root_val]
            root.left=build(left,mid-1)
            root.right=build(mid+1,right)

            return root
        return build(0,len(inorder)-1)
        """
        i=0
        def build(bound):
            nonlocal i
            if i==len(preorder) or preorder[i]>bound:
                return None
            root=TreeNode(preorder[i])
            i+=1
            root.left=build(root.val)
            root.right=build(bound)

            return root
        return build(float('inf'))