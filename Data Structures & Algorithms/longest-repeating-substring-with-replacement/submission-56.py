class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # only uppercase english chars and an int k 

        # choose up to k chars of the stirng, and replace them with
        # another uppercase English cahr

        # return the length of the longest substring

        # longest substring + at most k replacements -> sliding window, valid if size - maxf <= k

        l = 0

        count = {} # hashmap to keep track of frequency for each char in string s

        maxf = 0 # highest count of any one char seen so far

        res = 0

        # iterate through every char in the string s
        for r in range(len(s)):
            # keep track of frequency for the rightmost element, 0 by default if we haven't seen that character before
            count[s[r]] = 1 + count.get(s[r], 0)
            maxf = max(maxf, count[s[r]]) # reassign maxf to have value of the most reoccurring character we've seen so far
            if (r - l + 1 - maxf > k): # chars to replace > k, window too big
                count[s[l]] -= 1 # decrement count for leftmost element
                l += 1 # shrink by 1, enough since window only grew by 1
            res = max(res, r - l + 1) # longest valid window so far
        return res

        # tc: O(n), r moves n times and l moves at most once per step, O(1) work each, basically because we iterate through each char in the string s once

        # sc: O(1), only 26 uppercase english chars are possible so really only O(26) but this simplifies to O(1) since it is constant