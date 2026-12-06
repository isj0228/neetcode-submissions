class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        answer = []

        def backtracking(idx, current):
            if idx == len(nums):
                answer.append(current[:])
                return
            current.append(nums[idx])
            nxt_idx = idx + 1

            backtracking(nxt_idx, current)
            current.pop()
            
            while nxt_idx < len(nums) and nums[nxt_idx] == nums[nxt_idx - 1]:
                nxt_idx += 1
            
            backtracking(nxt_idx, current)
        
        backtracking(0, [])
        return answer
