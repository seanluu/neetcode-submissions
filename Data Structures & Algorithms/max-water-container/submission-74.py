class Solution:
    def maxArea(self, heights: List[int]) -> int:

        # most water indicates max amount of water

        l, r = 0, len(heights) - 1

        res = 0

        # use two pointers and work towards the center
        while l < r:
            # take lowest height for our container height
            # use (r - l) as our width since that will tell us the difference
            # area = height * width
            area = min(heights[l], heights[r]) * (r - l)
            res = max(res, area) # take container with most water

            # move the shorter side since it limits the water
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        return res

        # tc: O(n), each step moves l or r in by 1, so n - 1 steps total
        # sc: O(1), only l, r, area, res no matter how big heights is