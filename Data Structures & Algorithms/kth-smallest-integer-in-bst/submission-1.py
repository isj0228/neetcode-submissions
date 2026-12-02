from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        value , _= self.godown(root, k)
        return value
        
    def godown(self, node, k):
        if node is None or k == 0:
            return None, k
        ans, k = self.godown(node.left, k)
        if ans is not None:
            return ans, k
        
        k -= 1
        if k == 0:
            return node.val, k
        return self.godown(node.right, k)
        