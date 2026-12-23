class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        # sort so duplicates are next to each other (easy to skip) and so two pointers works
        nums.sort() 

        res = []

        # iterate through the index and val for each num in nums
        for i, a in enumerate(nums):
            if i > 0 and a == nums[i - 1]: # if not the first index and same value as the previous one, skip so we don't get duplicate triplets
                continue
            
            # use i + 1 since we want to avoid reusing the same num as i in our triplet
            l, r = i + 1, len(nums) - 1

            while l < r:
                # calculate threeSum
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0: # too big, move r left to get a smaller number since sorted
                    r -= 1
                elif threeSum < 0: # too small, too small, move l right to get a bigger number since sorted
                    l += 1 
                else:
                    res.append([a, nums[l], nums[r]]) # found an exact triplet that matches 0, add to our res array
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]: # skip same values for the 2nd number so we don't add the same triplet twice
                        l += 1 # do this by sliding forward

        return res

        # tc: O(n^2), sort is O(n log n), then for each i, the l/r pointers move at most n times
        # sc: O(1) extra besides the sort (since Python sort can use O(n)), res is output though so it doesn't count