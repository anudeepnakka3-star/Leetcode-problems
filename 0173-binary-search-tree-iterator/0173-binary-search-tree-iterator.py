# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.stack=[]
        self.pushall(root)
        

    def next(self) -> int:
        node=self.stack.pop()
        self.pushall(node.right)
        return node.val

    def hasNext(self) -> bool:
        if len(self.stack)!=0:
            return True
        else:
            return False
    def pushall(self,node):
        while node is not None:
            self.stack.append(node)
            node=node.left  


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()