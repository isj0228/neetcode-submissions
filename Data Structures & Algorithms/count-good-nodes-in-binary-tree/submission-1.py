# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.check(root, root.val)

    def check(self, node, val):
        if node is None:
            return 0
        if node.val >= val:
            return self.check(node.left, node.val) + self.check(node.right, node.val) + 1
        else:
            return self.check(node.left, val) + self.check(node.right, val)