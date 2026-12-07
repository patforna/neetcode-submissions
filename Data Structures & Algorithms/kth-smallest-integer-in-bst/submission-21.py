# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # thoughts/ideas:
    # - do an in-order walk (visits nodes in sorted order)
    # - maintain a counter and return when count == k
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        count  = 1
        def dfs(node):
            nonlocal count
            if not node:
                return

            result = dfs(node.left)
            if result:
                return result

            if count == k:
                return node
                                
            count += 1
            
            result = dfs(node.right)
            if result:
                return result

        result = dfs(root)
        return result.val if result else -1
