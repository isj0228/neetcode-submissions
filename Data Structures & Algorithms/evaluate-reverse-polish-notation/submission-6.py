class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for item in tokens:
            if item == "+" or item == "-" or item == "*" or item == "/":
                second = int(stack.pop())
                first = int(stack.pop())
                if item == "+":
                    item = first + second
                elif item == "-":
                    item = first - second
                elif item == "*":
                    item = first * second
                elif item == "/":
                    item = int(first / second)
                item = str(item)
            stack.append(item)
        return int(stack.pop())