class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        fresh = 0 # keep track of number of fresh fruits

        time = 0 # since we need to track min number of minutes

        q = deque() # use bfs since we want to explore layer by layer
        # each rotten orange checks its neighbors
        # fresh ones become rotten next minute (and fresh goes down)

        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        # need to put items in the queue, so we'll go cell by cell
        # count the fresh oranges, and add every rotten one as a starting point
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append((r, c)) # we want to explore the neighbors of this rotten fruit

        while q and fresh > 0:
            for i in range(len(q)): # only the oranges that rotted last minute
                r, c = q.popleft() # pop elements from the q
                for dr, dc in directions:
                    nr, nc = dr + r, dc + c
                    # off grid, or not a fresh orange, skip
                    if (nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != 1): 
                        continue
                    q.append((nr, nc)) # it spreads next minute
                    fresh -= 1 # one less fresh orange
                    grid[nr][nc] = 2 # rot it (also marks it visited)
            
            time += 1 # increment number of minutes, one layer done = one minute

        return time if fresh == 0 else -1 # -1 if some fresh orange could never be reached

        # tc: # tc: O(m * n), each cell is scanned once in setup, and each orange is added to and popped from q at most once, checking 4 neighbors
        # sc: O(m * n), q can hold up to every cell if lots of oranges are rotten at once