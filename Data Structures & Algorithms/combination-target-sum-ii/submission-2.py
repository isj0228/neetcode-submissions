class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        unique = set()
        answer = []
        array = []
        
        def backtracking(idx, remaining):
            if remaining == 0:
                answer.append(array[:])
                return
           
            for i in range(idx, len(candidates)):
                if i > idx and candidates[i] == candidates[i - 1]:
                    continue
            
                if candidates[i] > remaining:
                    break
            
                array.append(candidates[i])
                backtracking(i + 1, remaining - candidates[i])
                array.pop()

        candidates.sort()
        backtracking(0, target)
        return answer
            
            

            