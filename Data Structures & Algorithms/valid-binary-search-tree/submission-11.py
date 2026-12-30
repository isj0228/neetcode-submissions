# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.check(root, float('inf'), float('-inf'))

    def check(self, curr, mx, mn):
        if not curr:
            return True
        if curr.val >= mx or curr.val <= mn:
            return False

        return self.check(curr.left, curr.val, mn) and self.check(curr.right, mx, curr.val)

