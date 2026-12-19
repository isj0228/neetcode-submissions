# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        smaller = p.val
        larger = q.val
        if smaller > larger:
            smaller , larger = larger, smaller

        def helper(node, small, large):
            if not node:
                return None
            
            if small <= node.val <= large:
                return node
            
            if node.val == small or node.val == large:
                return node

            if node.val < small:
                return helper(node.right, small, large)
            
            else:
                return helper(node.left, small, large)
        
        return helper(root, smaller, larger)

        