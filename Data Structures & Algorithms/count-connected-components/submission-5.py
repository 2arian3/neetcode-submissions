class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        components = 0

        graph: dict[int, list[int]] = defaultdict(lambda: list())
        for e0, e1 in edges:
            graph[e0].append(e1)
            graph[e1].append(e0)

        visited = set()

        def _dfs(node: int):
            if node in visited:
                return

            visited.add(node)
            for nei in graph[node]:
                _dfs(nei)

        for i in range(n):
            if i not in visited:
                _dfs(i)
                components += 1

        return components