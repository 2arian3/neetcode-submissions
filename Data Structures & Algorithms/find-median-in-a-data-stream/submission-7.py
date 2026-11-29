class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        

    def addNum(self, num: int) -> None:
        if not self.max_heap:
            heapq.heappush(self.max_heap, -num)
            return
        
        max_top = -self.max_heap[0]

        if max_top > num:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)


        if len(self.max_heap) > len(self.min_heap) + 1:
            temp = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, temp)

        elif len(self.min_heap) > len(self.max_heap):
            temp = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -temp)

        return
        

    def findMedian(self) -> float:
        if (len(self.min_heap) + len(self.max_heap)) % 2 == 0:
            return (self.min_heap[0] - self.max_heap[0]) / 2.0
        
        return -self.max_heap[0] * 1.0
        