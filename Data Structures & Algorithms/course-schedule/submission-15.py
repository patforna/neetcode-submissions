from collections import defaultdict

class Solution:
    # turn it into a graph problem -> topological sort
    # compute in-degree for each node (course)
    # pick courses where in-degree is null
    # for each picked course, reduce in-degree of dependent courses by one
    # continue until all in degrees are one
    # if on one loop, no in-degrees reduce -> cycle -> false
    def canFinish(self, num_courses: int, prereqs: List[List[int]]) -> bool:
        
        dependents = defaultdict(list) # prereq -> dependents
        indegrees = {} # course -> indegree
        for course in range(num_courses):
            indegrees[course] = 0

        for course, prereq in prereqs:
            dependents[prereq].append(course)
            indegrees[course] += 1

        while indegrees:
            newly_taken = []
            for course, indegree in indegrees.items():
                # take the course if no prereqs
                if indegrees[course] == 0:
                    newly_taken.append(course)
                    # remove the course as a prereq from other courses
                    for dependent in dependents[course]:
                        indegrees[dependent] -= 1

            if not newly_taken: # cycle!
                return False

            for t in newly_taken:
                indegrees.pop(t)
                
        return True
