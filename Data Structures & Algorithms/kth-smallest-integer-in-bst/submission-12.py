# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # key idea:
    # - walk the tree - inorder (gives sorted)
    # - maintain a counter and return the node when counter == k
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        count = 0
        def dfs(node):
            nonlocal count
            if node:
                if result := dfs(node.left):
                    return result

                count += 1
                if count == k:
                    return node
                
                if result := dfs(node.right):
                    return result

        result = dfs(root)
        return result.val if result else None
