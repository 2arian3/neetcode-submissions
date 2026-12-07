class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+", "-", "*", "/"}
        stack = []

        for token in tokens:
            if token in operators:
                o1, o2 = stack.pop(), stack.pop()
                res = 0
                if token == "+":
                    res = o2 + o1
                elif token == "-":
                    res = o2 - o1
                elif token == "*":
                    res = o2 * o1
                else:
                    res = int(o2 / o1)
                stack.append(res)
            else:
                stack.append(int(token))

        return stack[-1]