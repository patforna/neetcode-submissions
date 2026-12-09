# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # thoughts/ideas
    # - it's not enough to check the direct children only
    # - every node in left subtree must be < than current node, ditto for right
    # - recursively walk tree, shrinking upper and lower bounds for nodes in the subtree
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def is_valid(node, upper, lower):
            if not node:
                return True
            
            if node.val <= lower or node.val >= upper:
                return False

            return is_valid(node.left, node.val, lower) and is_valid(node.right, upper, node.val)

        return is_valid(root, float("inf"), float("-inf"))