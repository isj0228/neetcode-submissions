from collections import deque
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows = len(heights)
        cols = len(heights[0])

        pq = deque()
        pacificflow = []
        aq = deque()
        atlanticflow = []
        both = deque()
        answer = []
        visitedp = [[False] * cols for _ in range(rows)]
        visiteda = [[False] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):

                if r == 0 or c == 0:
                    pq.append([r,c])
                    pacificflow.append([r,c])
                    visitedp[r][c] = True
                    
                if r == rows - 1 or c == cols - 1:
                    aq.append([r,c])
                    atlanticflow.append([r,c])
                    visiteda[r][c] = True

        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        
        while pq:
            r, c = pq.popleft()
            value = heights[r][c]
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and visitedp[nr][nc] == False and heights[nr][nc] >= value:
                    pacificflow.append([nr,nc])
                    pq.append([nr,nc])
                    visitedp[nr][nc] = True
        while aq:
            r, c = aq.popleft()
            value = heights[r][c]
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and visiteda[nr][nc] == False and heights[nr][nc] >= value:
                    atlanticflow.append([nr,nc])
                    aq.append([nr,nc])
                    visiteda[nr][nc] = True

        for a in atlanticflow:
            for p in pacificflow:
                if a == p:
                    answer.append(a)

        return answer