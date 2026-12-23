class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        cols = defaultdict(set) # create new hashset for new col
        rows = defaultdict(set) # create new hashset for a new row
        # this is to avoid duplicates
        squares = defaultdict(set)  # key is (r // 3, c // 3)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":  # empty, nothing to check
                    continue

                # seen in this row, col, or box already
                if (board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[(r // 3, c // 3)]):
                    return False

                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[(r // 3, c // 3)].add(board[r][c])
        return True  # no dupes anywhere