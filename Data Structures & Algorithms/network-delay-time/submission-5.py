class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjs: dict[int, list[tuple[int, int]]] = defaultdict(list)

        for u, v, t in times:
            adjs[u].append((v, t))
        
        dist = [float('inf') for _ in range(n)]
        dist[k - 1] = 0

        min_heap = [(0, k)]

        while min_heap:
            time, node = heapq.heappop(min_heap)

            if time > dist[node - 1]:
                continue

            for nei, weight in adjs[node]:
                if weight + time < dist[nei - 1]:
                    dist[nei - 1] = weight + time
                    heapq.heappush(min_heap, (weight + time, nei))

        return max(dist) if float('inf') not in dist else -1