# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val < q.val:
            small = p
            large = q
        else:
            large = p
            small = q
            
        if root is None or root is small or root is large:
            return root
        left = self.lowestCommonAncestor(root.left,p,q)
        right = self.lowestCommonAncestor(root.right,p,q)
        if root is small and right is large:
            return root
        elif root is large and left is small:
            return root
        elif left is small and right is large:
            return root
        elif left is not None and right is None:
            return left
        elif right is not None and left is None:
            return right
        else:
            return None
