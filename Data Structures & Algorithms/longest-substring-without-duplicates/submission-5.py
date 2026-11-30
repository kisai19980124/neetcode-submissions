class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        max_l = 0
        longest = ""
        for ch in s:
            while ch in longest:
                longest = longest[1:]
                max_l -=1
            longest = longest + ch
            max_l += 1 
            res = max(res,max_l)
        return res