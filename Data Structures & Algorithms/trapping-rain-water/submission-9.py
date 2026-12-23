class Solution:
    def trap(self, height: List[int]) -> int:

        res = 0

        # use two pointers to grab first and last index
        l, r = 0, len(height) - 1

        # keep track of the current height for
        # the left and right pointers
        # necessary since these two are always going to be changing and moving towards the center
        leftMax, rightMax = height[l], height[r]

        while l < r:
            # 
            if leftMax < rightMax:
                l += 1 # slide left pointer forward
                leftMax = max(leftMax, height[l]) # take best leftMax so far
                res += leftMax - height[l]
            else:
                r -= 1 # slide right pointer forward
                rightMax = max(rightMax, height[r]) # take best rightMax so far
                res += rightMax - height[r]
        return res