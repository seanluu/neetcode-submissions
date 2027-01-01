class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        # sorted input -> two pointers from both ends
        l, r = 0, len(numbers) - 1

        while l < r:  # l < r so we never use the same element twice
            bestSum = numbers[l] + numbers[r]  # sum of the two ends
            if bestSum > target:  # too big, move r left to get a smaller number
                r -= 1
            elif bestSum < target:  # too small, move l right to get a bigger number
                l += 1
            else:
                return [l + 1, r + 1]  # found it, +1 since answer is 1-indexed