from collections import defaultdict

class Solution:
    # thoughts/ideas:
    # - start a dfs/bfs from each node at a time
    # - if a start node is not in the visited set, it's part of a new components -> count
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()
        def dfs(n):
            if n in visited:
                return

            visited.add(n)

            for an in adj[n]:
                dfs(an)

        for i in range(n):
            if i not in visited:
                count += 1
            dfs(i)
            

        return count
