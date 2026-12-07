import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        for num in nums:
            if num not in hashmap.keys():
                hashmap[num] = 0
            hashmap[num] += 1
        
        heap = []
        for key in hashmap:
            heapq.heappush(heap, (-hashmap[key], key))
        
        answer = []
        for i in range(k):
            freq, num = heapq.heappop(heap)
            answer.append(num)
        
        return answer