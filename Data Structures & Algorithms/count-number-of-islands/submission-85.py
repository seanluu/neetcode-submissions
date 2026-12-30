class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        islands = 0

        def dfs(r, c):
            # if rows/cols are out of bounds, or if our current cell is 0
            # off the grid, or water / already visited, stop
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":
                return

            # mark as visited / as a 0 already since we've already searched it
            grid[r][c] = "0"

            # search every direction for the island
            for dr, dc in directions:
                dfs(dr + r, dc + c)

        # iterate through every cell
        for r in range(rows):
            for c in range(cols):
                # if current cell is a 1 aka land, land we haven't sunk yet, so it's a new island
                if grid[r][c] == "1":
                    dfs(r, c) # sink the whole island so it's never counted again
                    islands += 1 # increment the number of islands that we have

        return islands # return final number of islands

        # tc: O(n), we iterate through every cell of the grid once
        # sc: O(1), no crazy data structures were used here