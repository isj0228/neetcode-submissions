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
        q = deque()
        q.append(root)
        level = 1
        answer = []
        l = []
        while q:
            level -= 1
            current = q.popleft()
            l.append(current.val)
            if current.left is not None:
                q.append(current.left)    
            if current.right is not None:
                q.append(current.right)
            if level == 0:
                level = len(q)
                answer.append(l)
                l = []
        
        return answer


        
        