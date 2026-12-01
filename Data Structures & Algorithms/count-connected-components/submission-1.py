from collections import deque

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj_list = [[] for _ in range(n)]

        for u, v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        visited = set()
        q = deque()
        count = 0

        for key in range(n):
            if key not in visited:
                visited.add(key)
                q.append(key)
                count += 1
                while q:
                    node = q.popleft()
                    for nei in adj_list[node]:
                        if nei in visited:
                            continue
                        visited.add(nei)
                        q.append(nei)
                        
        
        return count


