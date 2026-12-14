class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        max_area = 0

        def _dfs(row: int, col: int) -> int:
            if not (0 <= row < ROWS and 0 <= col < COLS) or grid[row][col] == 0:
                return 0

            grid[row][col] = 0

            area = _dfs(row + 1, col) + _dfs(row, col + 1) + _dfs(row - 1, col) +_dfs(row, col - 1)

            return area + 1
            

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    max_area = max(max_area, _dfs(row, col))

        return max_area