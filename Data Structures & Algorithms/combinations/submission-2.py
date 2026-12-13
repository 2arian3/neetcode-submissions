class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []

        def _backtrack(i: int, comb: list[int]):
            if len(comb) == k:
                res.append(comb[:])
                return

            if i >= n or k - len(comb) > n - i + 1:
                return

            comb.append(i + 1)
            _backtrack(i + 1, comb)
            comb.pop()

            _backtrack(i + 1, comb)

        _backtrack(0, [])
        return res