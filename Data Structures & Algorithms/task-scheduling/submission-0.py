import heapq
from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        hashmap = {}
        for alph in tasks:
            if alph not in hashmap:
                hashmap[alph] = 0
            hashmap[alph] += 1

        heap = []
        
        for alph in hashmap:
            heapq.heappush(heap, (-hashmap[alph], alph))

        cooldown = deque()
        time = 0
        while heap or cooldown:
            while cooldown and cooldown[0][0] <= time:
                timer, freq, alph = cooldown.popleft()
                heapq.heappush(heap, (freq, alph))

            if heap:
                freq, alph = heapq.heappop(heap)
                freq += 1

                if freq < 0:
                    cooldown.append([time + n + 1, freq, alph])
            time += 1

        return time