class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        # base case: made a choice for every element, curr is a full subset
        # choices: either include nums[i] or exclude it
        # constraints: none, every comb of elements is a valid subset
        # backtracking step: pop the last added element to our curr path

        res = []

        # index, current path
        def dfs(i, curr):
            if i >= len(nums): # decided on every element, so curr is one full subset
                res.append(curr.copy()) # copy, since curr keeps changing after this
                return

            # choice #1: include nums[i]
            curr.append(nums[i])
            dfs(i + 1, curr)
            curr.pop() # undo the include so the exclude branch starts clean
            
            # choice #2: exclude nums[i]
            dfs(i + 1, curr)
        
        dfs(0, []) # start at index 0 with an empty subset

        return res

        # tc: O(n * 2^n), each num has 2 choices so there are 2^n subsets, and copying each one takes up to n
        # sc: O(n) extra, recursion goes n deep and curr holds up to n nums, res is output (n * 2^n)