class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        # Input: intervals = [[1,3],[1,5],[6,7]]
        # Output: [[1,5],[6,7]]

        # [1, 3] is already covered by [1, 5] so we can just merge

        # sort to be in numerical order
        intervals.sort(key = lambda i: i[0])

        res = [intervals[0]]

        for start, end in intervals[1:]:
            lastEnd = res[-1][1]

            if start <= lastEnd:
                res[-1][1] = max(lastEnd, end)
            else:
                res.append([start, end])

        return res
