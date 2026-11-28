class Solution:
    def validPalindrome(self, s: str) -> bool:
        
        l, r = 0, len(s) - 1

        while l < r:
            if s[l] != s[r]:
                yesLeft = s[l + 1 : r + 1]
                yesRight = s[l : r]
                return yesLeft == yesLeft[::-1] or yesRight == yesRight[::-1]
            l, r = l + 1, r - 1
        return True