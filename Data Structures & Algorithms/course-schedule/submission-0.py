from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # need to take b if want to take a
        in_degree = [0] * numCourses
        adj_graph = {}
        for course, prereq in prerequisites:
            if prereq not in adj_graph:
                adj_graph[prereq] = []
            adj_graph[prereq].append(course)
            in_degree[course] += 1
        
        q = deque()
        check = 0
        for course in range(numCourses):
            if not in_degree[course]:
                check += 1
                q.append(course)

        while q:
            prereq = q.popleft()
            for course in adj_graph.get(prereq, []):
                in_degree[course] -= 1
                if not in_degree[course]:
                    check += 1
                    q.append(course)

        if check == numCourses:
            return True
        
        return False

        
        
