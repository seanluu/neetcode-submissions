class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        # use a monotonic stack here since we are strictly
        # increasing/decreasing with looking for a warmer temp
        # on a future day

        stack = []
        
        res = [0] * len(temperatures) # autofill array with all 0s

        # iterate through every index and value in temperatures
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop() # temperature, index
                res[stackInd] = i - stackInd
            stack.append([t, i])

        return res
            
