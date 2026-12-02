class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])
        
        dirs = {
            (0, 1), (1, 0), (0, -1), (-1, 0)
        }

        min_cost = {(0, 0): 0}
        min_heap = [(0, 0, 0)]

        while min_heap:
            cost, row, col = heapq.heappop(min_heap)

            if (row, col) == (ROWS - 1, COLS - 1):
                break

            for d in dirs:
                n_row, n_col = d[0] + row, d[1] + col

                if n_row >= ROWS or n_row < 0 or n_col >= COLS or n_col < 0:
                    continue

                n_cost = max(cost, abs(heights[n_row][n_col] - heights[row][col]))

                pos = (n_row, n_col)

                if pos not in min_cost or n_cost < min_cost[pos]:
                    min_cost[pos] = n_cost
                    heapq.heappush(min_heap, (n_cost, n_row, n_col))

        
        return min_cost[(ROWS - 1, COLS - 1)]