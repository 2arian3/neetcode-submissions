class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)

        if grid[0][0] or grid[n - 1][n - 1]:
            return -1

        if n == 1:
            return 1

        q = deque([(0, 0)])

        while q:
            row, col = q.popleft()

            for row_dir in [-1, 0, 1]:
                for col_dir in [-1, 0, 1]:
                    if (row_dir, col_dir) == (0, 0):
                        continue
                    
                    n_row, n_col = row + row_dir, col + col_dir

                    if not (0 <= n_row < n and 0 <= n_col < n) or grid[n_row][n_col] != 0:
                        continue

                    grid[n_row][n_col] += grid[row][col] + 1

                    if (n_row, n_col) == (n - 1, n - 1):
                        return grid[n_row][n_col] + 1

                    q.append((n_row, n_col))

        return -1