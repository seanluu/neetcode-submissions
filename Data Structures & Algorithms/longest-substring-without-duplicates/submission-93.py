class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        # find the length of the longest substring without dupe chars

        # Input: s = "zxyzxyz"
        # Output: 3

        dupe = set() # empty set

        res = 0

        l = 0

        for r in range(len(s)):
            while s[r] in dupe:
                dupe.remove(s[l])
                l += 1
            dupe.add(s[r])
            res = max(res, r - l + 1)
        return res