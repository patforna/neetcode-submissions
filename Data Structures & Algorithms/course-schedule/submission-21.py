from collections import deque, defaultdict

class Solution:
    # topo sort
    # - build array of indegrees for each course
    # - take courses where indegree == 0
    # - then update the taken course's dependent courses and take the ones where indegree changed to 0
    # - use a queue to hold next courses to be taken
    # - if no more courses can be taken and not all courses have been taken -> cycle -> False
    def canFinish(self, num_courses: int, prereqs: List[List[int]]) -> bool:
        
        indegrees = [0] * num_courses
        dependents = defaultdict(list)
        for dep, pr in prereqs:
            dependents[pr].append(dep)
            indegrees[dep] += 1

        q = deque()
        for course in range(len(indegrees)):
            if indegrees[course] == 0:
                q.append(course)

        taken = []
        while q:
            cur = q.popleft()
            taken.append(cur)
            for dep in dependents[cur]:
                indegrees[dep] -= 1
                if indegrees[dep] == 0:
                    q.append(dep)

        return len(taken) == num_courses