class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # Time: O(m * n) loop over board at start and end, and dfs max explores entire board,
        # Space: O(m * n) recursion call stack for dfs max holds entire board

        ROWS, COLS = len(board), len(board[0])

        # mark all unsurrounded zeros, so work from edge inwards
        def dfs(r, c): # explores and marks all cells outwards from (r,c)
            if (r < 0 or r >= ROWS or 
                c < 0 or c >= COLS or 
                board[r][c] != 'O'):
                return

            # mark it as connected
            board[r][c] = '#'
            
            # explore as far as we can
            dfs(r, c + 1)
            dfs(r, c - 1)
            dfs(r + 1, c)
            dfs(r - 1, c)

        for c in range(COLS):
            dfs(0, c)
            dfs(ROWS - 1, c)

        for r in range(ROWS):
            dfs(r, 0)
            dfs(r, COLS - 1)


        # all remaining 0s on board are surrounded, so 0 -> X
        # then revert all edge connected 0s from # -> 0
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == '#':
                    board[r][c] = 'O'









