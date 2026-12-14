"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
class Solution:
    # redo 3:
    # two passes:
    # 1. walk the tree, copy nodes and put them in a dict from original -> copy
    # 2. set the neighbours, resolving copies
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
     
        copies = {}
        visited = set()
        def dfs(node):
            if node and node not in visited:
                visited.add(node)
                copies[node] = Node(node.val)
                for nb in node.neighbors:
                    dfs(nb)

        dfs(node)

        for orig, copy in copies.items():
            for nb in orig.neighbors:
                copy.neighbors.append(copies[nb])

        return copies[node] if node else None