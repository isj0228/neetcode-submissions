class DSU:
    def __init__(self, n):
        self.parent = {i : i for i in range(1,n + 1)}
        self.rank = [1] * n
    
    def find(self, node):
        curr = node
        while curr != self.parent[curr]:
            self.parent[curr] = self.parent[self.parent[curr]]
            curr = self.parent[curr]
        return curr
    
    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return False
        
        if pu > pv:
            pu, pv = pv, pu
        
        self.parent[pv] = pu
        self.rank[pu] += self.rank[pv]
        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        dsu = DSU(len(edges) + 1)
        first, second = edges[0][0], edges[0][1]
        for u, v in edges:
            if not dsu.union(u, v):
                first, second = u, v
        
        return [first, second]

        