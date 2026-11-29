class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        
        # Input: word1 = "abc", word2 = "xyz"
        # Output: "axbycz"

        # a from word1, x from word2 goes next
        # b from word1, y from word2 goes next
        # c from word1, z from word2 goes next

        # what we can do is swap every letter until we run out in one string
        # and then we just append the remaining chars from the longer string to the end

        i, j = 0, 0

        res = []

        while i < len(word1) and j < len(word2):
            res.append(word1[i])
            res.append(word2[j])
            i += 1
            j += 1
        res.append(word1[i:]) 
        res.append(word2[j:])
        return "".join(res)