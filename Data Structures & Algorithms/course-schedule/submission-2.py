from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        queue = deque()
        hashmap = {i : [] for i in range(numCourses)}
        count = [0] * numCourses

        for course, required in prerequisites:
            hashmap[required].append(course)
            count[course] += 1
        
        cleared = 0

        for i in range(numCourses):
            if count[i] == 0:
                queue.append((i, -1))
                cleared += 1
        
        while queue:
            curr, parent = queue.popleft()
            for item in hashmap[curr]:
                if item == parent:
                    continue
                count[item] -= 1
                if count[item] == 0:
                    cleared += 1
                    queue.append((item, curr))
        
        return cleared == numCourses

        


        