# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        left = self.helper(root.left)
        right = self.helper(root.right)

        self.isBalanced = True
        if abs(left - right) > 1:
            self.isBalanced = False
        
        return 1 + max(left, right)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.isBalanced = True

        self.helper(root)

        return self.isBalanced