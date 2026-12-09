class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        first = 0
        second = len(numbers) - 1

        while second > first:
            summ = numbers[first] + numbers[second]
            if summ == target:
                return [first + 1, second + 1]
            elif summ > target:
                second -= 1
            else:
                first += 1
                
            