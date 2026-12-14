class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        for val in nums:
            hashmap[val] = hashmap.get(val, 0) + 1
        
        bucket = [[] for _ in range(len(nums) + 1)]

        for key, value in hashmap.items():
            bucket[value].append(key)
        
        answer = []

        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                answer.append(num)
            
            if len(answer) == k:
                return answer
        return answer

        
