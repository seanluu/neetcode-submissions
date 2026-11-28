class Solution:
    def validPalindrome(self, s: str) -> bool:

        # Input: s = "abbadc"
        # Output: false

        # removing only 'c' or only 'd' still isn't a palindrome

        # suppose our left pointer is at 'a', and our right is at 'c'
        # clearly no match even if we remove 'c'

        l, r = 0, len(s) - 1

        while l < r:
            # chars don't match, so try deleting one
            if s[l] != s[r]:
                # s = "abbadc", l = 0, r = 5
                skipLeft = s[l + 1 : r + 1]   # s[1:6] = "bbadc", drops s[l]
                skipRight = s[l : r]          # s[0:5] = "abbad", drops s[r]
                # abc[::-1] -> cba, so just the string reversed
                return skipLeft == skipLeft[::-1] or skipRight == skipRight[::-1]
            l, r = l + 1, r - 1 # move pointers closer to center
        return True
