class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        for r in range(m):
            if target > matrix[r][n - 1]:
                continue
            for c in range(n):
                if target == matrix[r][c]:
                    return True
        

        return False