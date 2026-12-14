class Solution:

    def encode(self, strs: List[str]) -> str:
        ch = ''
        for word in strs:
            ch = ch + str(len(word)) + '#' + word
        return ch

    def decode(self, s: str) -> List[str]:
        
        nums = ""
        answer = []
        word = False
        for ch in s:
            if word:
                string += ch
                nums -= 1
                if not nums:
                    answer.append(string)
                    nums = ""
                    word = False 
            elif ch == '#':
                count = int(nums)
                if not count:
                    answer.append("")
                    nums = ""
                else:
                    word = True
                    string = ""
                    nums = count
            else:
                nums += ch
       
        return answer