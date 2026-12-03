class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["."] * n for _ in range(n)]
        cols = set()
        dig1 = set()
        dig2 = set()
        answer = []
        def backtracking(r):
            if r == n:
                answer.append(["".join(row) for row in board])
                return
            for c in range(n):
                if board[r][c] == ".":
                    if c not in cols and r - c not in dig1 and r + c not in dig2:
                        board[r][c] = "Q"
                        cols.add(c)
                        dig1.add(r - c)
                        dig2.add(r + c)
                        backtracking(r + 1)
                        board[r][c] = "."
                        cols.remove(c)
                        dig1.remove(r - c)
                        dig2.remove(r + c)
            return
        backtracking(0)
        return answer