class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for string in strs:
            parts.append(str(len(string)) + "#" + string)
        return "".join(parts)
    
    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []
        
        num = ""
        check = False
        answer = []
        for ch in s:
            if check:
                string += ch
                num -= 1
                if not num:
                    check = False
                    answer.append(string)
                    num = ""
            elif ch == "#":
                count = int(num)
                if count == 0:
                    answer.append("")
                    num = ""
                else:
                    check = True
                    string = ""
                    num = count       
            else:
                num += ch
        return answer
