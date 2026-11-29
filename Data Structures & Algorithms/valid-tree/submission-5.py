class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = {i: [] for i in range(n)}

        for e0, e1 in edges:
            graph[e0].append(e1)
            graph[e1].append(e0)

        
        seen = set()


        def dfs(node: int, parent: int, seen: set[int]) -> bool:
            if node in seen:
                return False

            seen.add(node)

            for nei in graph[node]:
                if nei is not parent and not dfs(nei, node, seen):
                    return False

            return True

        return dfs(0, -1, seen) and len(seen) == n