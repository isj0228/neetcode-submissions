from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        adj_list = {}
        in_degree = [0] * numCourses
        for course, prereq in prerequisites:
            if prereq not in adj_list:
                adj_list[prereq] = []
            adj_list[prereq].append(course)
            in_degree[course] += 1
        
        q = deque()
        answer = []

        for course in range(numCourses):
            if not in_degree[course]:
                q.append(course)

        print(in_degree)
        while q:
            current = q.popleft()
            answer.append(current)
            for course in adj_list.get(current, []):
                in_degree[course] -= 1
                if not in_degree[course]:
                    q.append(course)
        
        if len(answer) == numCourses:
            return answer
        
        return []

