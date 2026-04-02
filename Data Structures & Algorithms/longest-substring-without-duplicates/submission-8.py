class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 1
        max_len = 0
        while r < len(s):
            if not (s[r] in s[l:r]):
                max_len = max(max_len, len(s[l:r+1]))
                r += 1
            else:
                l += 1
        if len(s)==1: max_len = 1
        return max_len