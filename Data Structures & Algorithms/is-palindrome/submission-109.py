class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # use two pointers here since we work from first and end index back to the middle

        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not self.alphaNum(s[l]): # check left pointer to see if it is alphanumeric or not
                l += 1
            while l < r and not self.alphaNum(s[r]): # check right pointer to see if it is alphanumeric or not
                r -= 1
            if s[l].lower() != s[r].lower(): # case insensitive check case
                return False
            l, r = l + 1, r - 1 # move both pointers closer to center regardless of income

        return True # valid palindrome

    # consists of letters from A to Z, a to z, 0 to 9
    def alphaNum(self, c):
        return (ord('a') <= ord(c) <= ord('z') or
        ord('0') <= ord(c) <= ord('9') or
        ord('A') <= ord(c) <= ord('Z'))