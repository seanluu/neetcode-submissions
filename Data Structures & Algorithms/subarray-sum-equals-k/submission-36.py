class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        res = 0 # final

        currSum = 0 # keep track of current subarray sum we're on

        prefixSum = {0 : 1} # prefixSum returns 0, else 1

        # iterate through each num in the array
        for num in nums:
            currSum += num
            diff = currSum - k
            res += prefixSum.get(diff, 0)
            prefixSum[currSum] = 1 + prefixSum.get(currSum, 0)

        return res
