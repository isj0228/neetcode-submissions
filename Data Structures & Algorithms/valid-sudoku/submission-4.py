class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxes = [set() for _ in range(9)]
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                curr = board[r][c]

                if curr != ".":
                    box = (r // 3) * 3 + c // 3
                    if curr in rows[r] or curr in boxes[box] or curr in cols[c]:
                        return False

                    rows[r].add(curr)
                    boxes[box].add(curr)
                    cols[c].add(curr)
        print(boxes)
        print(rows)
        print(cols)
        return True
                