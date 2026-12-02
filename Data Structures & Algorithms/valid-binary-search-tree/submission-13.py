# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # thoughts/ideas:
    # - recursion
    # - base case: tree with no children is a valid bst
    # - tree is valid if every child in left subtree is < root - ditto for right.
    # - maintain and shrink lower/upper boundaries as you go down the tree
    # - Time O(n), Space O(h) (call stack)
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def is_valid(node, upper, lower):
            if not node:
                return True

            if node.val >= upper or node.val <= lower:
                return False

            return is_valid(node.left, node.val, lower) and is_valid(node.right, upper, node.val)

        return is_valid(root, float("inf"), float("-inf"))
    
