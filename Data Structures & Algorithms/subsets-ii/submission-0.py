class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        answer = []
        def backtracking(idx, lst):
            if idx == len(nums):
                answer.append(lst[:])
                return
            lst.append(nums[idx])
            backtracking(idx + 1, lst)
            lst.pop()
            
            nxt_idx = idx + 1
            while nxt_idx < len(nums) and nums[nxt_idx] == nums[idx]:
                nxt_idx += 1
            backtracking(nxt_idx, lst)
        backtracking(0,[])
        return answer