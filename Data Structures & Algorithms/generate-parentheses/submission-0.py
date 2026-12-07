class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        answer: list[str] = []
        path: list[str] = []
        def backtracking(open_cnt, close_cnt):

            if len(path) == 2 * n:
                answer.append("".join(path))
                return
            
            if open_cnt < n:
                path.append("(")
                backtracking(open_cnt + 1, close_cnt)
                path.pop()

            if close_cnt < open_cnt:
                path.append(")")
                backtracking(open_cnt, close_cnt + 1)
                path.pop()
        
        backtracking(0, 0)
        return answer