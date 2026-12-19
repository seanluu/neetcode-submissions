class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        # consecutive sequence is a sequence of elements in which each element
        # is exactly 1 greater than the previous element

        res = 0 # output is an integer

        numSet = set(nums) # use a hashset, since we want the longest consecutive based off the
        # numbers in our array nums 

        for num in nums:
            if num - 1 not in numSet:
                length = 1
                while num + length in numSet:
                    length += 1
                res = max(res, length)

        return res