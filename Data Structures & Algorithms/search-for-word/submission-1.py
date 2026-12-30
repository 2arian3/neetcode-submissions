class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])

        def _backtrack(row: int, col: int, i: int) -> bool:
            if i == len(word):
                return True

            if not (0 <= row < ROWS and 0 <= col < COLS) or word[i] != board[row][col] or board[row][col] == '.':
                return False
            
            board[row][col] = '.'

            res = _backtrack(row + 1, col, i + 1) or _backtrack(row, col + 1, i + 1) or _backtrack(row - 1, col, i + 1) or _backtrack(row, col - 1, i + 1)

            board[row][col] = word[i]

            return res

        for row in range(ROWS):
            for col in range(COLS):
                if _backtrack(row, col, 0):
                    return True

        return False