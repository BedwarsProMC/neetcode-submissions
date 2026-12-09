class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # Time: O(n!) - row 0 has n column choices, row 1 at most n-1, row 2 at most n-2...
        #       so at most n * (n-1) * (n-2) * ... * 1 = n! paths (diagonal pruning cuts more)

        # Space: O(n^2) - the board is n x n; the sets and recursion stack are O(n)
        #        (not counting the output)

        res = [] # output
        
        board = [['.'] * n for _ in range(n)]
        cols = set() # c
        posDiag = set() # r + c
        negDiag = set() # r - c

        def dfs(r):
            if r == n:
                res.append([''.join(row) for row in board])
                return

            for c in range(n):
                if c in cols or (r + c) in posDiag or (r - c) in negDiag:
                    continue
                
                # mark queen
                board[r][c] = 'Q'
                cols.add(c)
                posDiag.add(r + c)
                negDiag.add(r - c)

                # keep exploring
                dfs(r + 1)

                #backtrack
                board[r][c] = '.'
                cols.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)


        dfs(0)
        return res