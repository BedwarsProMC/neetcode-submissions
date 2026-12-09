class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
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