# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if root is None or p.val == root.val or q.val == root.val:
            return root
        
        pleft = p.val < root.val
        qleft = q.val < root.val
        
        # first split, means p < root < q or q < root < p from this node
        if pleft != qleft:
            return root
        
        # means p, q < root or root < p, q
        if pleft:
            return self.lowestCommonAncestor(root.left, p, q)
        return self.lowestCommonAncestor(root.right, p, q)

            
        
