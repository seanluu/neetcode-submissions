class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # use defaultdict(list) to create new group anagram lists if they don't already exist
        res = defaultdict(list)

        # iterate through every string once
        for s in strs:
            anagramS = ''.join(sorted(s)) # sort every string to be in alphabetical order
            res[anagramS].append(s) 
        return list(res.values())