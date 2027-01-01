class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        res = 0 # longest sequence so far (0 if empty)

        numSet = set(nums) # O(1) lookups, and no duplicates

        for num in numSet: # cleanup: loop over numSet so duplicates don't redo the same sequence
            if num - 1 not in numSet: # nothing before it, so it's the start of a sequence
                length = 1 # the start counts as 1
                while num + length in numSet: # keep going while the next number exists
                    length += 1
                res = max(res, length) # keep the longest
        return res

        # tc: O(n), building the set is n, and each number is counted by the while loop at most once since we only start at sequence starts
        # sc: O(n), numSet holds up to n numbers