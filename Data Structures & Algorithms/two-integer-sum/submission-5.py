class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq = {}
        
        for i, num in enumerate(nums):
            if num in freq:
                return [freq[num], i]
            freq[target - num] = i
        
       
