# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        def helper(root):
            nonlocal k

            if not root:
                return None

            node = helper(root.left)
            if node:
                return node

            k -= 1
            if k == 0:
                return root

            node = helper(root.right)
            if node:
                return node

            return None


        node = helper(root)
        return node.val
        