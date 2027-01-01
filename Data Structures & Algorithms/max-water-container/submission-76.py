class Solution:
    def maxArea(self, heights: List[int]) -> int:

        # pair of lines + max area + depends on distance between -> two pointers from both ends
        
        l, r = 0, len(heights) - 1 # start, end index

        res = 0

        # use two pointers until both meet
        while l < r:
            area = min(heights[l], heights[r]) * (r - l) # shorter bar is the height, r - l is the width
            res = max(res, area) # take best area we've seen so far 

            # left is shorter (or equal), it limits the water, so move it
            if heights[l] <= heights[r]:
                l += 1
            # right is shorter, it limits the water, so move it
            else:
                r -= 1

        return res # return final container with most water

        # tc: O(n), the gap between l and r starts at n - 1 and shrinks by 1 each loop
        # sc: O(1), just 4 ints (l, r, area, res) no matter the input size, no extra data structure that grows with n