class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        connections = defaultdict(lambda: 0)

        for t0, t1 in trust:
            connections[t1] += 1
            connections[t0] -= 1

        for person in range(1, n + 1):
            if connections[person] == n - 1:
                return person

        return -1