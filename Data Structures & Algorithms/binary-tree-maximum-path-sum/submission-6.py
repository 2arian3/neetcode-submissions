# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = float('-inf')

        def _dfs(node: TreeNode) -> int:
            nonlocal max_sum

            if not node:
                return 0

            left_sum = max(_dfs(node.left), 0)
            right_sum = max(_dfs(node.right), 0)

            max_sum = max(max_sum, left_sum + right_sum + node.val)

            return node.val + max(left_sum, right_sum)

        _dfs(root)
        return max_sum