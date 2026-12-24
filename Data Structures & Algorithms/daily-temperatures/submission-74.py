class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        # use a monotonic stack here since we are strictly
        # increasing/decreasing with looking for a warmer temp
        # on a future day

        # "next warmer day" -> monotonic decreasing stack, holds days still waiting for a warmer temp

        stack = []
        
        res = [0] * len(temperatures) # autofill array with all 0s

        # iterate through every index and value in temperatures
        for i, t in enumerate(temperatures):
            # while stack is non-empty, and today's temp is warmer than temp of the day on top of the stack 
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop() # temperature, index
                res[stackInd] = i - stackInd # calculate number of days distance
            stack.append([t, i]) # add temperature, index pair to the stack

        return res

        # tc: O(n), every day is pushed once and popped at most once
        # sc: O(n), stack can hold all n days if temps keep dropping
            
