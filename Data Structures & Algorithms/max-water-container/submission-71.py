class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l, r = 0, len(heights) - 1

        res = 0

        # use two pointers and work towards the center
        while l < r:
            # take lowest height for our container height
            # use (r - l) as our width since that will tell us the difference
            # area = height * length
            area = min(heights[l], heights[r]) * (r - l)
            res = max(res, area) # take container with most water

            # move the shorter wall, moving the taller one can't help since min stays capped
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        return res