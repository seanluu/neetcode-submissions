class Solution:
    def singleNumber(self, nums: List[int]) -> int:

        # given an array where every number appears exactly twice
        # except one, and we need to find that unique number

        # good fit for the XOR operation
        # a ^ a = 0 (a number XORed by itself cancels out)
        # a ^ 0 = a (XOR with 0 keeps the number unchanged)
        # XOR is commutative and associative, so order doesn't matter

        # therefore, all nums that appear twice will cancel each other out
        # the num that appears once will remain
        
        res = 0

        # iterate through each number
        for num in nums:
            res ^= num # a number seen twice flips the same bits twice and cancels out
        return res # should contain the single number