"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    # recursively copy
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        copies = {}
        def copy(node):
            if not node:
                return None

            if node in copies:
                return copies[node]
            
            cp = Node(node.val)
            copies[node] = cp
            for nb in node.neighbors:
                cp.neighbors.append(copy(nb))

            return cp

        return copy(node)