class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        box = [set() for _ in range(9)]
        for r in range(len(board)):
            visitedc = set()
            visitedr = set()
            for c in range(len(board)):
                if board[r][c] in visitedc or board[c][r] in visitedr or board[r][c] in box[r // 3 * 3 + c // 3]:
                    return False
                if board[r][c] != '.':
                    visitedc.add(board[r][c])
                    box[r // 3 * 3 + c // 3].add(board[r][c])
                if board[c][r] != '.':
                    visitedr.add(board[c][r])

        return True
