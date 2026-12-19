class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for ch in strs:
            s += str(len(ch)) + '#' + ch
        return s

    def decode(self, s: str) -> List[str]:
        check = False
        num = ""
        answer = []

        for ch in s:
            if check:
                string += ch
                num -= 1
                if not num:
                    answer.append(string)
                    num = ''
                    check = False
                continue
            if ch == '#':
                if int(num) > 0:
                    check = True
                    num = int(num)
                    string = ""
                else:
                    answer.append('')
            else:
                num += ch
        return answer
