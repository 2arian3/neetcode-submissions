class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        res = [False] * len(queries)

        adjs: dict[int, set[int]] = {}
        for course in range(numCourses):
            adjs[course] = set()

        for pre, course in prerequisites:
            adjs[course].add(pre)

        premap: dict[int, set[int]] = defaultdict(set)

        def dfs(course):
            if course in premap:
                return premap[course]

            for pre in adjs[course]:
                premap[course].add(pre)
                premap[course] |= dfs(pre)

            return premap[course]

        for course in range(numCourses):
            dfs(course)

        for i, [q0, q1] in enumerate(queries):
            if q0 in premap[q1]:
                res[i] = True

        return res