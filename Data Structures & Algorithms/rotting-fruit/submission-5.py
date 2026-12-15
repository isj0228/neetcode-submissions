from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        time = 0
        q = deque()
        visited = [[False] * cols for _ in range(rows)]
        total = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append([r, c])
                if grid[r][c] == 1:
                    total += 1
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        minute = len(q)
        
        while q:
            if not minute:
                time += 1
                minute = len(q)
            r, c = q.popleft()
            minute -= 1

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and not visited[nr][nc]:
                    visited[nr][nc] = True
                    q.append([nr, nc])
                    total -= 1
        
        if total:
            return -1
        else:
            return time
        
