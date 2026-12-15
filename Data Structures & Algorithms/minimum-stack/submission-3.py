class MinStack:

    def __init__(self):
        self.stack = []
        self.mincheck = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.mincheck or val <= self.mincheck[-1]:
            self.mincheck.append(val)

    def pop(self) -> None:
        current = self.stack.pop()
        if self.mincheck[-1] == current:
            self.mincheck.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.mincheck[-1]
        
