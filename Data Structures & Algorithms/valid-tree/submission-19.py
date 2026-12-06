class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj_list = [[] for _ in range(n)]

        for u, v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        visited = set()

        def dfs(node, par):
            visited.add(node)
            for nei in adj_list[node]:
                if nei == par:
                    continue
                if nei in visited:
                    return False
                if not dfs(nei,node):
                    return False
            return True
            
        if not dfs(0, -1):
            return False

        return len(visited) == n
                
