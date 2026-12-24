class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # return true if s2 contains a permutation of s1, or false otherwise
        # if a permutation of s1 exists as a substring of s2, then we return true 

        # this can be two pointers since we're working with a "substring"

        # Input: s1 = "abc", s2 = "lecabee"
        # Output: true

        # works since we can rearrange "cab" from s2 to get "abc" like we do in s1
        # therefore, we return true

        # Input: s1 = "abc", s2 = "lecaabee"
        # Output: false

        # does not work because "abc" can't be rearranged to be found in 
        # "lecaabee", since abc uses 1a 1b 1c, but caab uses 2a, 1b, 1c, 
        # and there's no way to rearrange to get a match, so we return False

        # clearly, the frequency for each character matters here, so we
        # should use hashmaps for each string s1 and s2 then compare

        # also means that sliding window works here since there is a certain num
        # of chars that must match with the other string for us to return True

        if len(s1) > len(s2):
            return False

        s1Count, s2Count = [0] * 26, [0] * 26
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1
            s2Count[ord(s2[i]) - ord('a')] += 1

        matches = 0
        for i in range(26):
            matches += (1 if s1Count[i] == s2Count[i] else 0)
        
        l = 0

        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True
        
            index = ord(s2[r]) - ord('a')
            s2Count[index] += 1
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] + 1 == s2Count[index]:
                matches -= 1
            
            index = ord(s2[l]) - ord('a')
            s2Count[index] -= 1
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] - 1 == s2Count[index]:
                matches -= 1
            l += 1
        return matches == 26