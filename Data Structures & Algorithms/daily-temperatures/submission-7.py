class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result, stack = [0 for _ in temperatures], []


        for i, temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                result[stack[-1][1]] = i - stack[-1][1]
                stack.pop()
            stack.append((temp, i))

        return result