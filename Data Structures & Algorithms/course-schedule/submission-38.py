from collections import deque, defaultdict

class Solution:
    # thoughts/ideas:
    # - topo sort
    # - compute indegree to each course
    # - take each course with indegree zero (queue)
    # - reduce indegree for each dependent course by 1
    #   - if count reaches zero, take course next
    #   - if no courses left to take, finish
    # - if number of courses taken == num of courses -> true; else cycle -> false
    def canFinish(self, num_courses: int, prereqs: List[List[int]]) -> bool:
        
        taken_count = 0
        indegrees = [0] * num_courses
        dependents = defaultdict(list)
        for dep, pr in prereqs:
            dependents[pr].append(dep)
            indegrees[dep] += 1
        q = deque(c for c in range(len(indegrees)) if indegrees[c] == 0)

        while q:
            course = q.popleft()
            taken_count += 1

            for dep in dependents[course]:
                indegrees[dep] -= 1
                if indegrees[dep] == 0:
                    q.append(dep)

        return taken_count == num_courses