"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    # this is the recursive solution
    # 
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        copies = {}
        def clone(node):
            if not node:
                return None

            if node not in copies:
                copies[node] = Node(node.val)
                for nb in node.neighbors:
                    copies[node].neighbors.append(clone(nb))

            return copies[node]
        
        return clone(node)