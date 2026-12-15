# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        hashmap = {}
        for idx, val in enumerate(inorder):
            hashmap[val] = idx
        
        def helper(preidx, instart, inend):
            if instart > inend:
                return None
            current = TreeNode(preorder[preidx])
            position = hashmap[current.val]
            left_size = position - instart

            current.left = helper(preidx + 1, instart, position - 1)
            current.right = helper(preidx + left_size + 1, position + 1, inend)
            return current  
        return helper(0,0, len(inorder) - 1)
        