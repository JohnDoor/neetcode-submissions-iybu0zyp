class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        i, common = 0, True
        prefix = ''
        min_str = len(strs[0])
        for j in range(len(strs)):
            min_str = min(min_str, len(strs[j])) 
        while common and i<min_str:
            c = strs[0][i]
            for j in range(len(strs)):
                if strs[j][i] == c:
                    continue
                else: 
                    return prefix
            prefix += c
            i += 1
        return prefix