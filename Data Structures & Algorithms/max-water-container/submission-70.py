class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l, r = 0, len(heights) - 1 # work from first to last index 
        
        res = 0

        while l < r:
            area = min(heights[l], heights[r]) * (r - l) # take lowest bar height and multiply by the width
            res = max(res, area) # take best area we've seen so far
            
            if heights[l] <= heights[r]: # move shorter bar snce it's limiting the height
                # moving the taller one can only shrink width without raising the min
                l += 1
            else:
                r -= 1

        return res

        # time complexity: O(n), iterate through every height once starting with l < r
        # space complexity: O(1), no crazy data structures used
