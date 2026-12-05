class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        answer = []
        lst = []
        contained = set()
        current = set()
        idx = 0
        def backtracking(lst):
            if len(lst) == len(nums):
                answer.append(lst[:])
                return
            for num in nums:
                if num not in current:
                    current.add(num)
                    lst.append(num)
                    backtracking(lst)
                    lst.pop()
                    current.remove(num)

        backtracking(lst)
        return answer


