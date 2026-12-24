class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        res = []

        # iterate through each interval once
        for i in range(len(intervals)):
            # current interval ends before new one starts, no overlap
            if newInterval[0] > intervals[i][1]:
                res.append(intervals[i]) # it's fully before, so keep it as is
            # new one ends before current starts, so new goes here
            elif newInterval[1] < intervals[i][0]:
                res.append(newInterval) # add newInterval to our res array
                return res + intervals[i:] # rest are sorted and after new, so add them all from i on
            else:
                # overlap, merge with min start and max end
                newInterval = [
                    min(newInterval[0], intervals[i][0]),
                    max(newInterval[1], intervals[i][1])
                ]
        res.append(newInterval) # new one goes last, or it merged with the last intervals
        return res

        # tc: O(n), each interval is checked once with O(1) work
        # sc: O(1) extra, res is the output (slicing builds part of the output too)