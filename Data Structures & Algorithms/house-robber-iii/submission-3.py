# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        can_rob_map, can_not_rob_map = defaultdict(lambda: 0), defaultdict(lambda: 0)

        def _dfs(node: Optional[TreeNode], can_rob: bool) -> int:
            if not node:
                return 0

            if can_rob and node in can_rob_map:
                return can_rob_map[node]
            
            elif not can_rob and node in can_not_rob_map:
                return can_not_rob_map[node]

            result = 0

            if can_rob:
                result = max(node.val + _dfs(node.left, False) + _dfs(node.right, False), _dfs(node.left, True) + _dfs(node.right, True))
                can_rob_map[node] = result

            else:
                result = _dfs(node.left, True) + _dfs(node.right, True)
                can_not_rob_map[node] = result

            return result

        return _dfs(root, True)
