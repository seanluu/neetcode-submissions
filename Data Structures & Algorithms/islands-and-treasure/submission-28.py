class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        rows, cols = len(grid), len(grid[0])

        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        # multi-source bfs from every treasure, layer = distance, 
        # so the first time we reach a cell is its shortest distance
        q = deque()

        visited = set()

        dist = 0 # starting layer

        # iterate through each cell and mark every treasure chest and add to our queue
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))
                    visited.add((r, c))

        while q:
            for i in range(len(q)): # only this layer
                r, c = q.popleft()
                grid[r][c] = dist # current layer = its distance to the nearest treasure
                for dr, dc in directions:
                    nr, nc = dr + r, dc + c
                    # if out of bounds for rows or cols, or water can't be traversed or cell has been visited already
                    if (nr < 0 or nc < 0 or nr >= rows or nc >= cols or grid[nr][nc] == -1 or (nr, nc) in visited):
                        continue
                    q.append((nr, nc)) # add to the queue to be considered later
                    visited.add((nr, nc)) # add to set to mark as visited
            dist += 1 # move onto the next layer

        # tc: O(m * n), each cell is scanned once in the setup loop, and each land cell is added to and popped from q at most once, checking 4 neighbors
        # sc: O(m * n), q and visited can hold up to every cell

        # m = number of rows, n = number of cols