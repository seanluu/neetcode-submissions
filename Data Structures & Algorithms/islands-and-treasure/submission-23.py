class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        INF = 2 ** 31 - 1 # unvisited land
        
        rows, cols = len(grid), len(grid[0])

        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        q = deque() # cells to spread from: (r, c)

        # every treasure is a starting point (distance 0)
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))

        dist = 0
        while q:
            for i in range(len(q)): # one layer = one step of distance
                row, col = q.popleft()
                for dr, dc in directions:
                    nr, nc = dr + row, dc + col
                    # off grid, or not unvisited land (wall, treasure, or already has a distance), skip
                    if (nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != INF): 
                        continue
                    q.append((nr, nc)) # spread from it next layer
                    grid[nr][nc] = dist + 1 # its shortest distance, also marks it visited
            dist += 1 # one layer done = one more step

        # tc: O(m * n), each cell is scanned once, and each land cell is added to and popped from q at most once, checking 4 neighbors
        # sc: O(m * n), q can hold up to every cell, no visited set since the distance