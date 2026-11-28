class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        # check if string itself can be reversed
        if s == s[::-1]:
            return True

        # iterate through each character in the string s
        for i in range(len(s)):
            # create new string that slices through each regular index
            # and one that slices through each regular index + 1
            newS = s[:i] + s[i + 1:]
            if newS == newS[::-1]: # if this is equiv to the reversed version, return True
                return True

        return False