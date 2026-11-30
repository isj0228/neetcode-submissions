from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])

        q = deque()

        def enqueue_boarder(r, c):
            if board[r][c] == "O":
                q.append([r,c])
                board[r][c] = "#"

        for r in range(rows):
            enqueue_boarder(r, 0)
            if cols > 1:
                enqueue_boarder(r, cols - 1)

        for c in range(cols):
            enqueue_boarder(0, c)
            if rows > 1:
                enqueue_boarder(rows - 1, c)
        
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                    q.append([nr, nc])
                    board[nr][nc] = "#"
        
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "#":
                    board[r][c] = "O"
        


