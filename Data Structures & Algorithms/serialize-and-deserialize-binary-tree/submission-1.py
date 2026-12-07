# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return "#,"
        
        return f"#{root.val}," + self.serialize(root.left) + self.serialize(root.right)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",")
        curr_index = 0

        def _dfs() -> TreeNode:
            nonlocal curr_index

            if curr_index == len(data) or len(data[curr_index]) == 1:
                return None
            
            node = TreeNode(val=int(data[curr_index][1:]))
            curr_index += 1
            node.left = _dfs()
            curr_index += 1
            node.right = _dfs()

            return node

        return _dfs()
