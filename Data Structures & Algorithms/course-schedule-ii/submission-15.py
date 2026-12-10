class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        order = []

        indegree = [0] * numCourses
        adjs = defaultdict(list)

        for course, pre in prerequisites:
            indegree[course] += 1
            adjs[pre].append(course)

        q = [course for course in range(numCourses) if indegree[course] == 0]
        q = deque(q)

        while q:
            course = q.popleft()
            order.append(course)

            for nei in adjs[course]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)

        return order if len(order) == numCourses else []