class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        fresh = 0 # keep track of number of fresh fruits

        time = 0 # since we need to track min number of minutes

        q = deque() # use bfs since we want to explore layer by layer
        # since we check a fresh fruit to see if it's neighbors with a rotten fruit
        # and if it is, then we also want to make that fresh fruit now rotten (and decrement fresh)

        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        # need to put items in the queue, so we'll go cell by cell
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append((r, c)) # we want to explore the neighbors of this rotten fruit

        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft() # pop elements from the q
                for dr, dc in directions:
                    nr, nc = dr + r, dc + c
                    if (nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] != 1):
                        continue
                    q.append((nr, nc))
                    fresh -= 1
                    grid[nr][nc] = 2
            
            time += 1

        return time if fresh == 0 else -1