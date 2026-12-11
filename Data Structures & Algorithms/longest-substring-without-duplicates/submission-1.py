class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        check = {}
        answer = 0
        left = 0
        for right, ch in enumerate(s):
            if ch in check:
                left = max(left, check[ch] + 1)
            check[ch] = right
            answer = max(answer, right - left + 1)
        return answer
            
            
