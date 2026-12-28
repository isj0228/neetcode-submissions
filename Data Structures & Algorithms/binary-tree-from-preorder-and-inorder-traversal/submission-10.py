# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inidx = {}
        for i, val in enumerate(inorder):
            inidx[val] = i
            
        def helper(preidx, instart, inend):
            if instart > inend:
                return None
            curr = TreeNode(preorder[preidx])
            idx = inidx[curr.val]
            left_size = idx - instart
            curr.left = helper(preidx + 1, instart, idx - 1)
            curr.right = helper(preidx + left_size + 1, idx + 1, inend)
            return curr
        
        return helper(0, 0, len(inorder) - 1)
        