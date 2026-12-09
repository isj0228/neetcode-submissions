import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        heap = []
        
        for x, y in points:
            length = x * x + y * y
            heapq.heappush(heap, (length, x, y))
        
        answer = []
        for _ in range(k):
            dist, x, y = heapq.heappop(heap)
            answer.append([x,y])

        return answer

            