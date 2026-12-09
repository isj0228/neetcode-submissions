from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj_list = [[] for _ in range(n)]
         
        for u, v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        visited = set()


        q = deque()
        q.append([0, -1])
        visited.add(0)
        
        while q:
            node, parent = q.popleft()
            for nei in adj_list[node]:
                if nei == parent:
                    continue
                if nei in visited:
                    return False
                visited.add(nei)
                q.append([nei, node])

        

        return len(visited) == n
        