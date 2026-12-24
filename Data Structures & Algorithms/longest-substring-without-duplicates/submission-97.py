class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        # use sliding window since there's a certain max substring we can
        # go before we start running into duplicate characters

        # also means we should use a hashset to avoid dupes

        charSet = set()

        l = 0 # left pointer to slide window and past invalids
        
        res = 0

        # start for loop from right pointer
        for r in range(len(s)):
            # if rightmost element is in the hashset
            while s[r] in charSet:
                charSet.remove(s[l]) # drop the leftmost char to shrink the window
                l += 1 # keep shrinking until s[r] isn't in the window
            charSet.add(s[r]) # add rightmost element to the hashset since
            # we know that it is not a duplicate element
            res = max(res, r - l + 1) # take longest substring so far
            # basically by taking the current length of the window
        return res

        # tc: O(n), each char gets added once and removed at most once, so 2n steps
        # sc: O(min(n, m)), set holds the window, capped by the m possible chars (about 128)