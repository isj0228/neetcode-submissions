class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for item in tokens:
            if item == '+':
                second = stack.pop()
                first = stack.pop()
                stack.append(int(first) + int(second))
            elif item == '-':
                second = stack.pop()
                first = stack.pop()
                stack.append(int(first) - int(second))
            elif item == '/':
                second = stack.pop()
                first = stack.pop()
                stack.append(int(int(first) / int(second)))
            elif item == '*':
                second = stack.pop()
                first = stack.pop()
                stack.append(int(first) * int(second))
            else:
                stack.append(item)
        
        return int(stack.pop())

        