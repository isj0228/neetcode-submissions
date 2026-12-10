class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for ch in s:
            if ch == "[" or ch == "{" or ch == "(":
                stack.append(ch)
            
            else:
                if not stack:
                    return False
                check = stack.pop()
                if ch == "]" and check != "[":
                    return False
                if ch == "}" and check != "{":
                    return False
                if ch == ")" and check != "(":
                    return False
        
        return stack == []


        