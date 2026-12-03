# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # same as previous but iterative with stack
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        stack = []
        cur = root
        while cur or stack:
            while cur: # to to leftmost
                stack.append(cur)
                cur = cur.left
            
            cur = stack.pop()
            count += 1
            if count == k:
                return cur.val
            
            cur = cur.right

        return -1