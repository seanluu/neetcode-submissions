class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # use two pointers here since we work from first and end index back to the middle

        l, r = 0, len(s) - 1

        while l < r:
            while l < r and not self.alphaNum(s[l]): # skip non-alphanumeric chars on the left (l < r so it can't pass r)
                l += 1
            while l < r and not self.alphaNum(s[r]): # skip non-alphanumeric chars on the right
                r -= 1
            if s[l].lower() != s[r].lower(): # compare ignoring case, mismatch means not a palindrome
                return False
            l, r = l + 1, r - 1 # both chars matched, move both toward the middle

        return True # valid palindrome

    # consists of letters from A to Z, a to z, 0 to 9
    def alphaNum(self, c):
        return (ord('a') <= ord(c) <= ord('z') or
        ord('0') <= ord(c) <= ord('9') or
        ord('A') <= ord(c) <= ord('Z'))

    # tc: O(n), iterate through each char in string s once
    # sc: O(1), only l and r, we skip chars in place instead of building a cleaned string (that would be O(n))