# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_below = 0
        
        def helper(root):
            
            if root is None:
                return -1
            nonlocal max_below
            left_value = helper(root.left) + 1
            right_value = helper(root.right) + 1
            max_below = max(left_value + right_value, max_below)
            return max(left_value, right_value)
        
        helper(root)
        return max_below