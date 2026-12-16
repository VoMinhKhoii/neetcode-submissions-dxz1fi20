# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        if p is None and q is None: return True

        if p is None and q is not None or p is not None and q is None: return False

        # if p.val == q.val: return True

        if p.val != q.val: return False
        
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # if root is None and subRoot is not None: return False

        # if root is not None and subRoot is None: return False
        
        # if root is None and subRoot is None: return True

        # if root.val == subRoot.val:
        #     return self.isSameTree(root, subRoot)
        
        return self.isSameTree(root.left, subRoot) or self.isSameTree(root.right, subRoot) or self.isSameTree(root, subRoot)