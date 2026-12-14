class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0],nums[1])
        memo = {}
        def recurse(i):
            if i < 0 :
                return 0
            if i in memo:
                return memo[i]
            
            memo[i] = max(recurse(i - 1), recurse(i - 2) + nums[i])
            return memo[i]

        return recurse(len(nums) - 1)

