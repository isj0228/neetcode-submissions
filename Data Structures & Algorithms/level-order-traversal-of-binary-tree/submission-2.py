from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if not root:
            return []
        q = deque()
        q.append(root)
        answer = []
        level = []
        while q:
            level = []
            curr_level = len(q)
            while curr_level > 0:
                node = q.popleft()
                level.append(node.val)
                curr_level -= 1
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            answer.append(level)
        
        return answer

