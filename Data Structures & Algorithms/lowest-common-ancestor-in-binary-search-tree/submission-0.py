# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:            
        path_p = find_path(root, p)
        path_q = find_path(root, q)

        lowest = root
        for i in range(min(len(path_p), len(path_q))):
            if path_p[i] != path_q[i]:
                break
            lowest = path_p[i]

        return lowest

def find_path(root, target):            
    path = []
    node = root
    while node:
        path.append(node)
        if node == target:
            break
        if target.val < node.val:
            node = node.left
        else:
            node = node.right

    return path