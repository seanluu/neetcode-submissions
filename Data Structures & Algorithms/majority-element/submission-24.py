class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        res = 0

        maxCount = 0

        # use a hashmap since we want to keep track of frequency for each element
        count = {}

        # iterate through each num in array nums once
        for num in nums:
            # keep track of frequency for each element
            count[num] = 1 + count.get(num, 0)

            # if curr max count is surpassed by another, replace it to
            # make it the new maxCount
            if maxCount < count[num]: 
                res = num # set the new majority element
                maxCount = count[num] # set the new maxCount since it was surpassed earlier
        return res