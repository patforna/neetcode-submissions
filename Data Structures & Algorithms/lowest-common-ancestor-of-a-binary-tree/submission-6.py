# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    # look for p and q in left and right subtree
    # if both are left, repe
    def lowestCommonAncestor(self, node: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not node or node == p or node == q: # reached the end or found a target node
            return node

        left = self.lowestCommonAncestor(node.left, p, q) # search in left subtree
        right = self.lowestCommonAncestor(node.right, p, q) # search in right subtree

        # if found in separate subtrees (doesn't matter which one is where)
        # we found the split point -> lowest common ancestor
        if left and right:
            return node

        return left or right