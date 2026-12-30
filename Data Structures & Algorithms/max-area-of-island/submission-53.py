class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        # bfs works here too (dfs also works), we just need to visit every cell of the island once and count them
        
        rows, cols = len(grid), len(grid[0])

        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        area = 0

        def bfs(r, c):
            q = deque() # cells of this island still to explore
            grid[r][c] = 0 # mark as visited 
            q.append((r, c)) # add cell to the queue to be looked at
            res = 1 # count the starting cell

            while q:
                row, col = q.popleft()
                # search every direction
                for dr, dc in directions:
                    nr, nc = dr + row, dc + col
                    # check if rows or cols are out of bounds, water or already visited, so we skip that neighbor
                    if (nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] == 0):
                        continue
                    q.append((nr, nc)) # add to queue, its neighbors get checked when we pop it
                    grid[nr][nc] = 0 # mark it visited right away so nobody adds it again
                    res += 1 # one more cell in this island
            return res

            # bfs pattern:
            # 1. q.append -> check its neighbors later
            # 2. mark visited right away -> never added twice
            # 3. problem's work -> count / fresh -= 1 / set distance

        # iterate through every cell once
        for r in range(rows):
            for c in range(cols):
                # if cell is land or a 1
                if grid[r][c] == 1:
                    area = max(area, bfs(r, c)) # run bfs to see if there is an island with more area

        return area