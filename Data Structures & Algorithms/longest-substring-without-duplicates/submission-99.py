class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        # find length of the longest substring without dupe chars
        # -> use a hashset so no dupes
        # -> use max

        # sliding window applies since it is a substring with conditions
        # more specifically, we need to find the optimal length without dupe chars

        dupe = set() # chars in the current window, no repeats allowed

        l = 0 # left pointer, slide forward if window becomes invalid or to shrink it

        res = 0 # output is an integer

        # r = new char, check if it's already in the current window
        for r in range(len(s)):
            while s[r] in dupe: # while rightmost element is in our set
                dupe.remove(s[l]) # drop the leftmost char to shrink, keep going until s[r]'s dupe is out
                l += 1 # slide forward since window is now invalid
            dupe.add(s[r]) # add rightmost element to our set, since we know it isn't a dupe
            res = max(res, r - l + 1) # choose best size window we've seen so far without dupe chars
        return res # return final longest substring without repeating chars

        # tc: O(n), r moves n times, and l moves forward at most n times total across all the while loops, 
        # so about 2n steps since l = O(n), r = O(n), so O(n) + O(n) = O(n)
        # sc: O(n), set holds at most the chars in the current window, which is at most n