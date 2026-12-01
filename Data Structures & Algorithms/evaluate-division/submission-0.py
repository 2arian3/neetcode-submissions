class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        equation_to_value: dict[tuple[str, str], float] = {}
        graph: dict[str, list[str]] = defaultdict(list)
        valid_vars: set[str] = set()

        for eq, value in zip(equations, values):
            equation_to_value[tuple(eq)] = value
            equation_to_value[tuple(reversed(eq))] = 1 / value
            equation_to_value[tuple([eq[0], eq[0]])] = 1.0
            equation_to_value[tuple([eq[1], eq[1]])] = 1.0
            graph[eq[0]].append(eq[1])
            graph[eq[1]].append(eq[0])
            valid_vars.add(eq[0])
            valid_vars.add(eq[1])


        def _dfs(curr: tuple[str, str], seen: set[tuple[str, str]], res: float, parent: str, query: tuple[str, str]) -> float:
            if any([query[0] not in valid_vars, query[1] not in valid_vars]):
                return -1.0

            if curr == query:
                return res

            equation_to_value[curr] = res
            seen.add(curr)

            for nei in graph[curr[1]]:
                if nei == parent:
                    continue

                next_query = tuple([curr[1], nei])
                res_query = tuple([curr[0], nei])

                if res_query not in seen and next_query in equation_to_value:
                    temp = _dfs(res_query, seen, res * equation_to_value[next_query], nei, query)
                    if temp != -1.0:
                        return temp

            return -1.0

        result: list[float] = [_dfs(tuple([query[0], query[0]]), set(), 1.0, None, tuple(query)) for query in queries]

        return result