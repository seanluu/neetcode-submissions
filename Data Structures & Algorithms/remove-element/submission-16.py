class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        # use two pointers since it says we should remove all occurrences
        # of val in nums in-place

        i = 0 

        # iterate through each num in nums
        for j in range(len(nums)):
            if nums[j] != val:
                nums[i] = nums[j]
                i += 1
        return i