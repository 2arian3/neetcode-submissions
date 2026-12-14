class Solution:
    def calculate(self, s: str) -> int:
        num = 0
        op = "+"
        stack = []

        for i, c in enumerate(s):
            if c.isdigit():
                num = num * 10 + int(c)

            if c in "+-/*" or i == len(s) - 1:
                if op == "+":
                    stack.append(num)
                elif op == "-":
                    stack.append(-num)
                elif op == "*":
                    stack.append(stack.pop() * num)
                elif op == "/":
                    stack.append(int(stack.pop() / num))                

                if c in "+-/*":
                    num = 0
                    op = c

        return sum(stack)