class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        res = 0

        maxCount = 0

        # use a hashmap since we want to keep track of frequency for each element
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)
            if maxCount < count[num]: 
                res = num
                maxCount = count[num]
        return res