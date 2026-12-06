# 155. Min Stack
# https://leetcode.com/problems/min-stack/description/
# Beats: 32.76% (As part of Claude OOPS Learning)
class MinStack:

    def __init__(self):
        self.stack = []
        self.mins = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if len(self.mins) == 0:
            self.mins.append(value)
        else:
            self.mins.append(min(self.mins[-1], value))

    def pop(self) -> None:
        self.stack.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mins[-1]
