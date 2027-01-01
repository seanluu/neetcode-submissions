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

        # tc: O(n * 2^n)
        #   - each dfs call makes 2 calls (include nums[i], exclude nums[i]) -> 2 branches
        #   - each call does i + 1 and stops at i == n -> n levels deep
        #   - branches ^ levels = 2^n finished subsets at the bottom
        #   - each finished subset gets copied into res, a copy takes up to n
        #   - so 2^n subsets * n per copy = O(n * 2^n)

        # sc: O(n) extra
        #   - recursion goes n levels deep, so up to n calls on the stack at once
        #   - curr holds at most n nums (one per level)
        #   - res holds 2^n subsets of up to n nums = O(n * 2^n), but it's the output so it doesn't count