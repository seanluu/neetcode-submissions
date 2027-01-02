class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        pac = set() # top, left sides
        atl = set() # bot, right sides

        # use both as sets since we should mark as visited for each respective ocean

        rows, cols = len(heights), len(heights[0])

        # skip if off grid, already reached for this ocean, or lower than where we came from (we're climbing uphill from the ocean)
        def dfs(r, c, visit, prevHeight):
            if (r < 0 or c < 0 or r >= rows or c >= cols or heights[r][c] < prevHeight or (r, c) in visit):
                return

            # mark cell as visited
            visit.add((r, c))

            # run dfs on each direction
            # this cell's height becomes the new prev
            dfs(r + 1, c, visit, heights[r][c])
            dfs(r - 1, c, visit, heights[r][c])
            dfs(r, c + 1, visit, heights[r][c])
            dfs(r, c - 1, visit, heights[r][c])

        # order doesn't necessarily matter here
        # iterate through every col
        # top row touches pacific, bottom row touches atlantic
        for c in range(cols):
            dfs(0, c, pac, heights[0][c]) 
            dfs(rows - 1, c, atl, heights[rows - 1][c])

        # iterate through every row
        # left col touches pacific, right col touches atlantic
        for r in range(rows):
            dfs(r, 0, pac, heights[r][0]) 
            dfs(r, cols - 1, atl, heights[r][cols - 1])

        res = []

        # iterate through every cell
        for r in range(rows):
            for c in range(cols):
                # check if pair is in pacific and atlantic oceans
                if (r, c) in pac and (r, c) in atl:
                    res.append([r, c]) # we want to append a list (based on example output being [ [2, 0] ]... )

        return res

        # tc: O(m * n), each ocean's dfs visits each cell at most once (the set stops repeats), so 2 * m * n, plus one final scan of m * n
        # sc: O(m * n), pac and atl can each hold every cell, and recursion can go up to m * n deep, res is output
        # m = rows, n = cols
