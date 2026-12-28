class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = {i : [] for i in range(9)}
        cols = {i : [] for i in range(9)}
        boxes = {i : [] for i in range(9)}


        for r in range(9):
            for c in range(9):
                if board[r][c] != ".":
                    curr = board[r][c]
                    box = r // 3 * 3 + c // 3
                    if curr in cols[c] or curr in rows[r] or curr in boxes[box]:
                        return False
                    
                    rows[r].append(curr)
                    cols[c].append(curr)
                    boxes[box].append(curr)
        
        return True
                
        