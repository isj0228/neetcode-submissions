from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        q = deque([root])
        answer = []

        while q:
            level = len(q)
            current_level = []

            for _ in range(level):
                current = q.popleft()
                current_level.append(current.val)
                if current.left is not None:
                    q.append(current.left)    
                if current.right is not None:
                    q.append(current.right)
            answer.append(current_level)
        return answer


        
        