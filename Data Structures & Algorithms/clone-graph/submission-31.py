"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    # thoughts / ideas: 
    # - two passes:
    #   1. walk graph, copy nodes and put them in a hashamp: orig -> copy
    #   2. go through nodes again and set neighbours by resolving orig -> copy
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        copies = {}
        def dfs(node):
            if not node or node in copies:
                return

            copies[node] = Node(node.val)
            for nb in node.neighbors:
                dfs(nb)

        dfs(node)

        for orig, copy in copies.items():
            for nb in orig.neighbors:
                copy.neighbors.append(copies[nb])

        return copies[node] if node else None

    # thoughts / ideas
    # - recursively copy
    # - keeping track of copies in case of ciruclar refernces
    def cloneGraphRec(self, node: Optional['Node']) -> Optional['Node']:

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
