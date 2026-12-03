class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxes = [set() for _ in range(9)]
        for r in range(9):
            visitedr = set()
            visitedc = set()

            for c in range(9):
                row = board[r][c]
                col = board[c][r]
                
                if row != ".":
                    box = (r // 3) * 3 + (c // 3)

                    if row in visitedr or row in boxes[box]:
                        return False
                    
                    visitedr.add(row)
                    boxes[box].add(row)
                
                if col != ".":
                    if col in visitedc:
                        return False
                    
                    visitedc.add(col)

        return True
