"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    # recursively copy
    # - gotcha: maintain a map of copies so we don't re-copy
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        copies = {}
        def clone(node):
            if not node:
                return None

            if node in copies:
                return copies[node]
            
            copy = Node(node.val)
            copies[node] = copy
            for nb in node.neighbors:
                copy.neighbors.append(clone(nb))

            return copy

        return clone(node)