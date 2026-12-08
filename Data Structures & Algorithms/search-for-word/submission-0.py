class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        rows = len(board)
        cols = len(board[0])
        visited = [[False] * cols for _ in range(rows)]
        if rows * cols < len(word):
            return False

        def backtracking(r,c, idx):
            if idx == len(word):
                return True

            for dr, dc in directions:
                        nr = r + dr
                        nc = c + dc
                        if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == word[idx] and not visited[nr][nc]:

                            visited[nr][nc] = True

                            if backtracking(nr, nc, idx + 1):
                                return True

                            visited[nr][nc] = False
            
            return False

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    visited[r][c] = True
                    if backtracking(r, c, 1):
                        return True
                    visited[r][c] = False
        return False