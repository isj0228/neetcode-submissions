class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = {}
        for string in strs:
            check = tuple(sorted(string))
            if check not in dictionary:
                dictionary[check] = []
            dictionary[check].append(string)
        
        answer = list(dictionary.values())
        return answer
