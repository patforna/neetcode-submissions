# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # thoughts/ideas:
    # - **inorder** (not pre-order!) walk gives us the elements in sorted order
    # - when processing node, keep track of counter and stop when counter == k
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        count = 1
        def dfs(node): # inorder dfs
            nonlocal count
            if node:
                if result := dfs(node.left):
                    return result

                if count == k:
                    return node
                count += 1
                
                if result := dfs(node.right):
                    return result

            return None

        result = dfs(root)
        return result.val if result else -1