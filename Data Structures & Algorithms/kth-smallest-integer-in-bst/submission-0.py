from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        q = deque()
        newq = self.godown(root, q, k)
        return newq.pop()
        
    def godown(self, root, q, k):
        if len(q) == k:
            return q
        if root is None:
            return q
        newq = self.godown(root.left, q, k)
        if len(q) != k:
            newq.append(root.val)
        if len(q) != k:
            newq = self.godown(root.right, newq, k)
        return newq
        