class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        check = {']' : '[', '}' : '{', ')': '('}
        for ch in s:
            if ch in check:
                if not stack:
                    return False
                prev = stack.pop()
                if check[ch] != prev:
                    return False
                continue
            stack.append(ch)

        return not bool(stack)