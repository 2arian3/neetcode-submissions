# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def _dfs(node: TreeNode, maxSeen: int):
            if not node:
                return

            if node.val >= maxSeen:
                nonlocal count
                count += 1

            _dfs(node.left, max(maxSeen, node.val))
            _dfs(node.right, max(maxSeen, node.val))

        _dfs(root, float('-inf'))

        return count