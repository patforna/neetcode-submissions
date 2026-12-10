# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # thoughts/ideas:
    # - in-order walk gives us the elements in sorted order
    # - keep count of visited nodes and return when count == k
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        count = 0
        def visit(node):
            nonlocal count                        
            if not node:
                return None

            if result := visit(node.left):
                return result

            count += 1
            if count == k:
                return node
            
            if result := visit(node.right):
                return result

        result = visit(root)
        return result.val if result else -1