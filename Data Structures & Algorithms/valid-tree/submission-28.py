class DSU:
    def __init__(self, n):
        self.parent = {i : i for i in range(n)}
        self.count = [1] * n
    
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
        
        if self.count[pu] > self.count[pv]:
            pv, pu = pu, pv
        self.parent[pu] = pv
        self.count[pv] += self.count[pu]
        return True

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        dsu = DSU(n)

        count = 0
        for u, v in edges:
            if not dsu.union(u, v):
                return False
            count += 1
        
        return count == n - 1
        