# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        if p.val > q.val :
            larger = p
            smaller = q
        else:
            larger = q
            smaller = p
        def recurse(node, larger, smaller):
            if node == None:
                return node
            if node == p or node == q or (node.val < larger.val and node.val > smaller.val):
                return node
            if node.val > larger.val:
                return recurse(node.left, larger, smaller)
            else:
                return recurse(node.right, larger, smaller)

        answer = recurse(root, larger, smaller)
        return answer

