class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def _backtrack(opened: int, closed: int, curr: list[str]):
            if opened > n or closed > n or closed > opened:
                return

            if n == closed == opened:
                res.append("".join(curr))
                return

            curr += "("
            _backtrack(opened + 1, closed, curr)
            curr.pop()

            curr += ")"
            _backtrack(opened, closed + 1, curr)
            curr.pop()

        _backtrack(0, 0, [])
        return res