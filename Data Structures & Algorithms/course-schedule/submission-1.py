from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = [0] * numCourses
        adj_graph = {}

        for course, pre in prerequisites:
            adj_graph[pre] = adj_graph.get(pre, [])
            adj_graph[pre].append(course)
            adj_list[course] += 1
        
        q = deque()
        check = 0

        for i in range(numCourses):
            if not adj_list[i]:
                check += 1
                q.append(i)
        
        while q:
            current = q.popleft()
            for items in adj_graph.get(current, []):
                adj_list[items] -= 1
                if not adj_list[items]:
                    check += 1
                    q.append(items)
        return check == numCourses


        