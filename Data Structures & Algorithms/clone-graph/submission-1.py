"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    # thoughts/ideas:
    # two passes:
    # 1 - create a copy of all nodes - store them in a dict: original -> copy
    # 2 - set neighbors
    def cloneGraph(self, start: Optional['Node']) -> Optional['Node']:
        if not start:
            return None
        
        visited = set()
        stack = [start]
        copies = {}
        while stack:
            node = stack.pop()
            if node in visited:
                continue

            copies[node] = Node(node.val)
            visited.add(node)

            for next in node.neighbors:
                stack.append(next)

        for node, copy in copies.items():            
            for nb in node.neighbors:
                copy.neighbors.append(copies[nb])

        return copies[start]