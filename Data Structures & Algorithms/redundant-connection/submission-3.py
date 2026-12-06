class DSU:
    def __init__(self, num_of_nodes: int = 0):
        self.parents = [i for i in range(num_of_nodes + 1)]
        self.ranks = [1 for i in range(num_of_nodes + 1)]

    def _find(self, node: int):
        while node != self.parents[node]:
            node = self.parents[node]

        return node

    def union(self, a: int, b: int) -> bool:
        parent_a = self._find(a)
        parent_b = self._find(b)

        if parent_a == parent_b:
            return False

        rank_a, rank_b = self.ranks[parent_a], self.ranks[parent_b]

        if rank_a > rank_b:
            self.parents[parent_b] = parent_a
            self.ranks[parent_b] += self.ranks[parent_a]
        else:
            self.parents[parent_a] = parent_b
            self.ranks[parent_a] += self.ranks[parent_b]

        return True


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        dsu = DSU(num_of_nodes = len(edges))

        for edge in edges:
            if not dsu.union(edge[0], edge[1]):
                return edge

        return []