class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0],nums[1])
        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = nums[1]

        def recurse(idx):
            if idx == len(nums):
                return
            dp[idx] = max(dp[idx - 1], dp[idx - 2] + nums[idx])
            recurse(idx + 1)

        recurse(1)
        print(dp[len(nums) - 1])
        return dp[len(nums) - 1]

