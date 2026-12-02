class MinStack:

    def __init__(self):
        self.stack = []
        self.curr_min = float('inf')


    def push(self, val: int) -> None:
        self.stack.append((val, self.curr_min))
        self.curr_min = min(self.curr_min, val)


    def pop(self) -> None:
        value, self.curr_min = self.stack.pop()

        return value


    def top(self) -> int:
        return self.stack[-1][0]


    def getMin(self) -> int:
        return self.curr_min
