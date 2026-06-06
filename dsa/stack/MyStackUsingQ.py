from collections import deque


# using 2 queues
class MyStackUsingQ:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        self.q2.append(x)
        while self.q1:
            self.q2.append(self.q1.popleft)

        self.q1, self.q2 = self.q2, self.q1  ##swap

    def pop(self) -> int:
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return len(self.q1) == 0


"""
Space complexity: O(n) ---need to check for large data set '
"""


class MyStack:

    def __init__(self):
        self.q = None

    def push(self, x: int) -> None:
        self.q = deque(
            [x, self.q]
        )  # create new ques and add x followed by old q reference

    def pop(self) -> int:
        top = self.q.popleft()  # last cvalue for stack
        self.q = self.q.popleft()  # kee next value ready for pop
        return top  # top goes out as pop

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return not self.q
