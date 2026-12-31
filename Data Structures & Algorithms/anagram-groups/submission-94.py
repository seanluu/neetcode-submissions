class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res = defaultdict(list) # create a new list if it doesn't exist for the group anagram already

        # iterate through every string once
        for s in strs:
            anagramS = ''.join(sorted(s)) # sort every string in alphabetical order
            res[anagramS].append(s) # add each string to their respective group anagram
        return list(res.values()) # return all group anagrams in list format