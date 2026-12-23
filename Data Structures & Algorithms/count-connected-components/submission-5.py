from collections import defaultdict

class Solution:
    # thoughts/ideas:
    # - iterate from 0 to n and start a dfs at each node
    # - maintain a global visited set
    # - if the node at the start of the dfs is not in the visited set, it's part of a disconnected component
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adjacents = defaultdict(list)
        for a, b in edges:
            adjacents[a].append(b)
            adjacents[b].append(a)
        
        visited = set()
        def dfs(node):
            if node in visited:
                return
            
            visited.add(node)
            for a in adjacents[node]:
                dfs(a)


        component_count = 0
        for start in range(n):
            if start not in visited:
                component_count += 1

            dfs(start)

        return component_count