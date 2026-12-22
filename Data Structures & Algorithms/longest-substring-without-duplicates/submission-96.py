class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # use sliding window here since we want to find how long we can go
        # before we get a dupe char
        
        dupe = set() # use a hashset since we don't want dupe chars

        l = 0

        res = 0

        for r in range(len(s)):
            while s[r] in dupe:
                dupe.remove(s[l])
                l += 1
            dupe.add(s[r])
            res = max(res, r - l + 1)
        return res