from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])

        q = deque()
        region = [[False] * cols for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O" and (r == 0 or r == rows - 1 or c == 0 or c == cols - 1):
                    q.append([r,c])
                    region[r][c] = True
        
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and region[nr][nc] == False and board[nr][nc] == "O":
                    region[nr][nc] = True
                    q.append([nr, nc])
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O" and region[r][c] == False:
                    board[r][c] = "X"
        


