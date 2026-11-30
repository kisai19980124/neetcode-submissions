class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        max_l = 0
        mp = {}
        start_window = 0
        for i in range(len(s)):
            if s[i] in mp:
                start_window = max(start_window, mp[s[i]]+1)
            mp[s[i]] = i
            max_l = i - start_window +1
            res = max(res, max_l)
        return res
