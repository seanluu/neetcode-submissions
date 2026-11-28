class Solution:
    def validPalindrome(self, s: str) -> bool:
        # already a palindrome, no deletion needed
        if s == s[::-1]:
            return True

        # try deleting each character one at a time
        for i in range(len(s)):
            newS = s[:i] + s[i + 1:]  # s without s[i]
            if newS == newS[::-1]:   # palindrome after this deletion?
                return True

        return False

# Time: O(n^2), Space: O(n)