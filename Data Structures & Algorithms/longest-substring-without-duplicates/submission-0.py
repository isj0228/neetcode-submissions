from collections import deque
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        visited = set()
        q = deque()
        answer = 0
        for ch in s:
            if ch in visited:
                current = q.popleft()
                visited.remove(current)
                while current != ch:
                    current = q.popleft()
                    visited.remove(current)
            q.append(ch)
            visited.add(ch)
            answer = max(answer, len(q))
        
        return answer
            
            
