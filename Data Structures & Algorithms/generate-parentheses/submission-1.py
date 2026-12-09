class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        answer = []
        lst = []

        def backtracking(open_cnt, close_cnt):
            
            if len(lst) == n * 2:
                
                answer.append("".join(lst))
                return
            if open_cnt < n:
                lst.append("(")
                backtracking(open_cnt + 1, close_cnt)
                lst.pop()
            if close_cnt < open_cnt:
                lst.append(")")
                backtracking(open_cnt, close_cnt + 1)
                lst.pop()
            
        backtracking(0, 0)
        print(answer)
        return answer
