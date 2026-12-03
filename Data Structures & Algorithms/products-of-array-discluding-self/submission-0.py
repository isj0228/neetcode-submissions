class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        suf = [1] * (len(nums) + 1)
        pre = [1] * (len(nums) + 1)

        for i in range(1,len(nums) + 1):
            pre[i] = pre[i - 1] * nums[i - 1]
            suf[len(nums) - i] = suf[len(nums) + 1 - i] * nums[len(nums) - i]
        ans = []
        for i in range(len(nums)):
            ans.append(suf[i + 1] * pre[i])
        
        return ans