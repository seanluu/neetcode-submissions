class Solution:
    def validPalindrome(self, s: str) -> bool:

        # Input: s = "abbadc"
        # Output: false

        # can't make a palindrome even if we only remove 'd' or 'c'

        # suppose our left pointer is at 'a', and our right is at 'c'
        # clearly no match even if we remove 'c'

        l, r = 0, len(s) - 1

        while l < r:
            if s[l] != s[r]:
                skipLeft = s[l + 1 : r + 1]
                skipRight = s[l : r]
                return skipLeft == skipLeft[::-1] or skipRight == skipRight[::-1]
            l, r = l + 1, r - 1
        return True
