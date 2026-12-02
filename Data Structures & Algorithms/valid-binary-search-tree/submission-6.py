# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.check(root,float('inf'),float('-inf'))

    def check(self, root, mx, mn):

        if root is None:
            return True
        if root.val >= mx:
            return False
        if root.val <= mn:
            return False
        return self.check(root.left,root.val,mn) and self.check(root.right,mx,root.val)
        