# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # thoguhts/ideas:
    # - walk the tree, maintaining upper / lower boundaries    
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def is_valid(node, lower, upper):
            if not node:
                return True

            if node.val <= lower or node.val >= upper:
                return False

            return is_valid(node.left, lower, node.val) and is_valid(node.right, node.val, upper)

        return is_valid(root, float("-inf"), float("inf"))