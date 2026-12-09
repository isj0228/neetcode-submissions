class DSU:
    def __init__(self, n):
        self.parent = {i : i for i in range(n)}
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

        if self.rank[pu] > self.rank[pv]:
            pu, pv = pv, pu
        
        self.parent[pv] = pu
        self.rank[pu] += self.rank[pv]
        return True

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = DSU(n)
        for u,v in edges:
            if not graph.union(u, v):
                return False
        
        return len(edges)== (n - 1)

        