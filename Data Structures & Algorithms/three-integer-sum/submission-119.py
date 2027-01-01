class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        # sort + two pointers: fix a, then find pairs to the right that sum to -a 
        # and # sorted means we can move l/r based on the sum, and skip dupes by 
        # comparing to the prev value

        nums.sort() # sort so dupes are next to each other and two pointers works

        res = []
        
        # iterate through each index and value
        for i, a in enumerate(nums):
            if i > 0 and a == nums[i - 1]: # not the first index and same value as the prev one
                continue # skip because it is a duplicate value

            l, r = i + 1, len(nums) - 1 # search only to the right of i

            # use two pointers until they both overlap
            while l < r:
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0: # too big, decre right pointer to find hopefully a value that makes our threeSum = 0
                    r -= 1 
                elif threeSum < 0: # too small, incre left pointer to find hopefully a value that makes our threeSum = 0
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]]) # found a valid triplet
                    l += 1 # move left pointer forward
                    r -= 1 # move right pointer backwards
                    while l < r and nums[l] == nums[l - 1]: # skip any additional duplicate values in our triplet
                        l += 1

        return res

        # tc: O(n^2), sort is O(n log n), then for each of the n values of i, l and r move at most n times
        # sc: O(n), for Python's sort, even though it's in place
