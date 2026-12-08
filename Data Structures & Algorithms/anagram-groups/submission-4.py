class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = {}
        for string in strs:
            check = tuple(sorted(string))
            if check not in dictionary:
                dictionary[check] = []
            dictionary[check].append(string)
        
        answer = []
        for key, value in dictionary.items():
            current = []
            for i in range(len(value)):
                current.append(value[i])
            answer.append(current)
        
        return answer
