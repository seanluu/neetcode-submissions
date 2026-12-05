class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # build the common prefix one char at a time; stays "" if nothing matches
        res = ""

        # use strs[0] as the reference and check each index
        for i in range(len(strs[0])):
            for s in strs:
                # stop if s is too short, or its char at i doesn't match
                if i == len(s) or s[i] != strs[0][i]:
                    return res
            # every string matched at index i, so add that char to the prefix
            res += strs[0][i]
        return res