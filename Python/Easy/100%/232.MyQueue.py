# 232. Implement Queue using Stacks
# https://leetcode.com/problems/implement-queue-using-stacks/description/
# Beats: 100.00% [As part of Claude OOPS Learning]
class MyQueue:

    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x: int) -> None:
        self.in_stack.append(x)

    def pop(self) -> int:
        if self.out_stack == []:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
            return self.out_stack.pop()
        else:
            return self.out_stack.pop()

    def peek(self) -> int:
        if self.out_stack == []:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
            return self.out_stack[-1]
        else:
            return self.out_stack[-1]

    def empty(self) -> bool:
        return not self.in_stack and not self.out_stack
