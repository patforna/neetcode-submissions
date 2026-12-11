"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    # two passes:
    # 1. one graph walk copying the nodes
    # 2. setting the neighbours
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        copies = {}
        stack = [node]
        visited = set()
        while stack:
            cur = stack.pop()
            visited.add(cur)
            copies[cur] = Node(cur.val)
            for next in cur.neighbors:
                if next not in visited:
                    stack.append(next)

        for orig, copy in copies.items():
            for onb in orig.neighbors:
                copy.neighbors.append(copies[onb])

        return copies[node]