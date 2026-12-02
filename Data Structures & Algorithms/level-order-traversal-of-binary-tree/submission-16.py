# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    # thoughts/ideas
    # - use bfs
    # - group by level
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = []
        q = deque([root])        
        while q:
            nodes = []
            while q:
                if n := q.popleft():
                    nodes.append(n)
                
            if nodes:
                result.append(n.val for n in nodes)
            
            for n in nodes:
                q.append(n.left)
                q.append(n.right)

        return result