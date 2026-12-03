class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)

        max_heap = [-count for count in counts.values()]
        heapq.heapify(max_heap)

        cooldown = deque()
        time = 0

        while max_heap or cooldown:
            time += 1

            if max_heap:
                count = heapq.heappop(max_heap) + 1

                if count < 0:
                    cooldown.append((count, time + n))

            if cooldown and cooldown[0][1] == time:
                count, _ = cooldown.popleft()
                heapq.heappush(max_heap, count)

        return time