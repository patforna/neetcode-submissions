from collections import defaultdict, deque

class Solution:
    def canFinish(self, num_courses: int, prereqs: List[List[int]]) -> bool:
        
        indegrees = [0] * num_courses # course -> indegree
        dependents = defaultdict(list)
        for course, prereq in prereqs:
            indegrees[course] += 1
            dependents[prereq].append(course)

        q = deque()
        for course in range(len(indegrees)):
            if indegrees[course] == 0:
                q.append(course)

        taken = []
        while q:
            next = q.popleft()
            taken.append(next)
            for course in dependents[next]:
                indegrees[course] -= 1
                if indegrees[course] == 0:
                    q.append(course)

        return len(taken) == num_courses