from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        count = 0
        q = deque()
        visited = [[False] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and not visited[r][c]:
                    q.append([r, c])
                    count += 1
                    while q:
                        r, c = q.popleft()
                        for dr, dc in directions:
                            nr = r + dr
                            nc = c + dc
                            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc] and grid[nr][nc] == "1":
                                visited[nr][nc] = True
                                q.append([nr, nc])
        
        return count
