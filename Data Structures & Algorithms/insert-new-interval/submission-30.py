class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        res = []

        # iterate through each interval once
        for i in range(len(intervals)):
            # current interval ends before new interval starts, no overlap
            if newInterval[0] > intervals[i][1]:
                res.append(intervals[i]) # it's fully before, so keep it as is
            # new interval ends before current interval starts, so new goes here
            elif newInterval[1] < intervals[i][0]:
                res.append(newInterval) # add newInterval to our res array
                return res + intervals[i:] # rest are after new and can't overlap, add them all and return so new isn't added twice
                # intervals[i:] just grabs everything from i onward including i itself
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