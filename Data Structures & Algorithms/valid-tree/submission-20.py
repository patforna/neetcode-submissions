from collections import defaultdict

class Solution:
    # thoughts ideas
    # - build adjacency list
    # - dfs through tree
    # - false on cycles
    # - make sure graph is connected (visited nodes == n)
    # - keep track of visited edges so we don't go back on a used edge
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()
        visited_edges = set()
        def dfs(n):
            if n in visited:
                return False

            visited.add(n)
            for an in adj[n]:
                if (n, an) in visited_edges or (an, n) in visited_edges:
                    continue
                
                visited_edges.add((n, an))
                if not dfs(an):
                    return False

            return True

        return dfs(0) and len(visited) == n