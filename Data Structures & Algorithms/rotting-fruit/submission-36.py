class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        fresh = 0

        time = 0

        q = deque()

        # iterate through each cell once
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1: # if fresh fruit then increment count
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c)) # starting points for rotting fruit, then we check other neighbors to see if applicable
        
        # while we still have fresh fruit and items in our queue that are rotten
        while fresh > 0 and q:
            for i in range(len(q)): # only the oranges that rotted last minute
                r, c = q.popleft()
                # explore all 4 directions
                for dr, dc in directions:
                    nr, nc = dr + r, dc + c
                    # bounds check and also ensures only fresh fruit gets through
                    # valid ones get added to explore next minute
                    if (nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != 1):
                        continue
                    q.append((nr, nc))
                    grid[nr][nc] = 2 # mark as rotten fruit 
                    fresh -= 1 # decrement number of fresh fruit
            time += 1 # increment time since every layer we explore is an additional minute

        return time if fresh == 0 else -1 # -1 if some fresh fruit could never be reached
        
        # tc: O(m * n), each cell is scanned once in setup, and each orange is added to and popped from q at most once, checking 4 neighbors
        # sc: O(m * n), q can hold up to every cell if lots of oranges are rotten at once

        # m = number of rows, n = number of cols