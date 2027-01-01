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
                return 0
            nonlocal max_below
            left_value = helper(root.left)
            right_value = helper(root.right)
            max_below = max(left_value + right_value, max_below)
            return max(left_value, right_value) + 1
        
        helper(root)
        return max_below