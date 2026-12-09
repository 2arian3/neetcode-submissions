"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        new_node_map: dict[int, 'Node'] = {1: Node(val=node.val)}

        q = deque([node])
        explored = set()

        while q:
            node_to_explore = q.popleft()

            for nei in node_to_explore.neighbors:
                if nei.val not in new_node_map:
                    new_node_map[nei.val] = Node(val=nei.val)
                    q.append(nei)
                new_nei = new_node_map[nei.val]
                new_node_map[node_to_explore.val].neighbors.append(new_nei)

        return new_node_map[1]
