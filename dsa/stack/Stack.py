class Stack:

    def __init__(self):
        self.stack = []

    def push(self, data: int):
        self.stack.append(data)

    def pop(self):
        return self.stack.pop()
