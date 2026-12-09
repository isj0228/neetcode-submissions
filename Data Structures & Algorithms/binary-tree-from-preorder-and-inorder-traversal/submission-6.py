# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index = {}
        for i, num in enumerate(inorder):
            index[num] = i

        def build(prestart, instart, inend):
            if instart > inend:
                return None
            root = TreeNode(preorder[prestart])
            position = index[root.val]
            left_size = position - instart
            
            root.left = build(prestart + 1, instart, position - 1)
            root.right = build(prestart + left_size + 1, position + 1, inend)
            return root

        return build(0, 0, len(inorder) - 1)