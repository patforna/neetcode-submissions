from collections import defaultdict

class Solution:
    # thoughts/ideas:
    # - FIXME: not 100% on how to deal with the "undirected" part
    #   FOR EXAMPLE: what if in Example 1 we had [4, 1] instead of [1, 4]. I don't think our algo would work.
    #   - Ah... maybe we should track edges visited?
    # - a DAG is a tree, i.e. the problem is the same as checking if the graph has cycles
    # - also, if we have a disconnected graph -> return false
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        adjacents = defaultdict(list)
        for a, b in edges:
            adjacents[a].append(b)
            adjacents[b].append(a) # make sure we track edges so we don't loop back

        nodes_visited = set()
        edges_visited = set()
        def dfs(node):
            if node in nodes_visited: # cycle!
                return False # TODO: what's more idiomatic, returning false or raising an exception?

            nodes_visited.add(node)
            for an in adjacents[node]:
                if (an, node) in edges_visited or (node, an) in edges_visited:
                    continue

                edges_visited.add((node, an))
                if not dfs(an):
                    return False

            return True

        if dfs(0) == False:
            return False

        return len(nodes_visited) == n