# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = -1

        def _dfs(node: Optional[TreeNode]) -> int:
            if not node:
                return 0

            left_diameter = _dfs(node.left)
            right_diameter = _dfs(node.right)

            nonlocal diameter
            diameter = max(diameter, left_diameter + right_diameter)

            return 1 + max(left_diameter, right_diameter)
        
        _dfs(root)
        return diameter