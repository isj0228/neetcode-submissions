class MinStack:

    def __init__(self):
        self.stack = []
        self.mini = []
        self.smallest = float('inf')

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val <= self.smallest:
            self.mini.append(val)
            self.smallest = val
        

    def pop(self) -> None:
        curr = self.stack.pop()
        if curr == self.smallest:
            self.mini.pop()
            if self.mini:
                self.smallest = self.mini[-1]
            else:
                self.smallest = float('inf')
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.smallest
