# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def helper(current, maximum, minimum):
            if not current:
                return True
            
            if current.val >= maximum or current.val <= minimum:
                return False
            return helper(current.left, current.val, minimum) and helper(current.right, maximum, current.val)
    
        return helper(root, float('inf'), float('-inf'))
        

        
        