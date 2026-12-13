class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []


        def _backtrack(i: int, curr_sum: int, curr: list[int]):
            if curr_sum == target:
                res.append(curr[:])
                return
                
            if i == len(candidates) or curr_sum > target:
                return

            curr.append(candidates[i])
            _backtrack(i + 1, curr_sum + candidates[i], curr)
            curr.pop()

            while i < len(candidates) - 1 and candidates[i] == candidates[i + 1]:
                i += 1

            _backtrack(i + 1, curr_sum, curr)

        
        _backtrack(0, 0, [])
        return res