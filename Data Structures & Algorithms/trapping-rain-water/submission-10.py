class Solution:
    def trap(self, height: List[int]) -> int:

        res = 0

        # use two pointers to grab first and last index
        l, r = 0, len(height) - 1

        # keep track of the tallest height seen so far on each side
        # necessary since water at a spot depends on the tallest wall
        # on each side
        leftMax, rightMax = height[l], height[r]

        while l < r:
            # smaller max side is limit so we can safely settle that side
            if leftMax < rightMax:
                l += 1 # slide left pointer to the right
                leftMax = max(leftMax, height[l]) # take best leftMax so far
                res += leftMax - height[l] # water here = left wall - bar height, never negative since we updated leftMax first
            else:
                r -= 1 # slide right pointer to the left
                rightMax = max(rightMax, height[r]) # take best rightMax so far
                res += rightMax - height[r] # water here = right wall - bar height, never negative since we updated rightMax first
        return res

        # tc: O(n), each step moves l or r in by 1, so n - 1 steps total
        # sc: O(1), only l, r, leftMax, rightMax, res, no matter how big height is