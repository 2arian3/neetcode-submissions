class Solution:
    def getMaximumGold(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dirs = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        def _is_valid(row, col):
            return 0 <= row < ROWS and 0 <= col < COLS

        
        def _dfs(row, col) -> int:
            if not _is_valid(row, col) or grid[row][col] == 0:
                return 0

            temp = grid[row][col]
            gold = 0
            grid[row][col] = 0

            for rd, cd in dirs:
                gold = max(gold, _dfs(row + rd, col + cd))

            grid[row][col] = temp

            return gold + temp
        
        max_gold = 0

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] != 0:
                    max_gold = max(max_gold, _dfs(row, col))

        return max_gold
