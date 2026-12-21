class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.min_heap = []
        self.k = k

        for num in nums:
            self.add(num)

    def _check(self, num: int) -> bool:
        return len(self.min_heap) == self.k and num <= self.min_heap[0]

    def add(self, val: int) -> int:
        if not self._check(val):
            heapq.heappush(self.min_heap, val)
            if len(self.min_heap) > self.k:
                heapq.heappop(self.min_heap)

        return self.min_heap[0]