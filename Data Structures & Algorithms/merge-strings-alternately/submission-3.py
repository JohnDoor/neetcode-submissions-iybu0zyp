class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i_1, i_2 = 0, 0
        word = ''
        while i_1 < min(len(word1), len(word2)) or i_2 < min(len(word1), len(word2)):
            word += word1[i_1]
            word += word2[i_2]
            i_1 += 1
            i_2 += 1
        if len(word1) > len(word2):
            while i_1 < len(word1):
                word += word1[i_1]
                i_1 += 1
        elif len(word2) > len(word1):
            while i_2 < len(word2):
                word += word2[i_2]
                i_2 += 1
        return word