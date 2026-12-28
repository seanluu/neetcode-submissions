class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]] # not used, since the 4 calls are written out below, can delete

        def dfs(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0: # off grid, water, or already visited, so it adds 0 to the area
                return 0

            grid[r][c] = 0 # sink it so no other direction counts it again

            return 1 + (dfs(r + 1, c) + # this cell (1) + everything reachable down, up, right, left
            dfs(r - 1, c) + 
            dfs(r, c + 1) + 
            dfs(r, c - 1))

        area = 0

        for r in range(rows):
            for c in range(cols):
                area = max(area, dfs(r, c)) # dfs gives this island's size, or 0 if water, keep the biggest

        return area

        # tc: O(m * n), each cell is scanned once and each land cell is sunk once, checking 4 neighbors
        # sc: O(m * n) worst case, recursion can go as deep as every cell if it's all land, grid is changed in place