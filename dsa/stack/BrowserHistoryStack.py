class BrowserHistoryStack:
    def __init__(self, homepage: str):
        self.back = [homepage]
        self.forward = []

    def visit(self, url: str) -> None:
        self.back.append(url)
        self.forward = []

    def backward(self, steps: int) -> str:
        while steps > 0 and len(self.back) > 1:
            self.forward.append(self.back.pop())

        return self.back[-1]

    def forward(self, steps: int) -> str:
        while steps > 0 and self.forward:
            self.back.append(self.forward.pop())

        return self.back[-1]
