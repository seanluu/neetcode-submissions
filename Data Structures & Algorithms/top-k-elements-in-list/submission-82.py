class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # top k -> use a heap
        
        res = []

        # should use a hashmap to keep track of frequency for elements
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        heap = []

         # 1. make the buckets: one per possible count, from 0 to len(nums)
        freq = [ [] for i in range(len(nums) + 1)] 

        # 2. drop every number into the bucket for its count
        for num, cnt in count.items():
            freq[cnt].append(num) 

        # descending order since we start from top most freq elements and work our way down
        # start, stop, step
        for i in range(len(freq) - 1, -1, -1):
            for num in freq[i]: # every num that appears i times
                res.append(num) # add said number
                if len(res) == k: # if we've found exactly k numbers then we're done
                    return res # return final top K elements

