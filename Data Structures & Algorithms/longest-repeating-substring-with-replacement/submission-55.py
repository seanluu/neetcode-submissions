class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # only uppercase english chars and an int k 

        # choose up to k chars of the stirng, and replace them with
        # another uppercase English cahr

        # return the length of the longest substring

        # use sliding window since there is a longest and certain answer they want

        l = 0

        count = {} # hashmap to keep track of frequency for each char in string s

        maxf = 0 # keep track of most reoccuring char

        res = 0

        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)
            maxf = max(maxf, count[s[r]])
            if (r - l + 1 - maxf > k):
                count[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res