class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []

        board = [['.'] * n for _ in range(n)]

        col = set()
        posDiag = set()
        negDiag = set()

        def dfs(r): # explores the board row by row, as each row can have one queen at a time
            
            # base case, if reach end, valid solution
            # otherwise the backtracking prunes of solutions that are invlaid
            if r == n:
                res.append([''.join(row) for row in board])
                return

            # for each row we know try to see if can continue exploring with each column
            # first find a valid col
            for c in range(n):
                # prune: we dont place queen in col where could be attacked
                if c in col or (r + c) in posDiag or (r - c) in negDiag:
                    continue

                # explore this potentially valid solution
                # record queeen here and keep recursively exploring remaining rows  
                col.add(c)
                posDiag.add(r + c)
                negDiag.add(r - c)
                board[r][c] = 'Q'

                dfs(r + 1)

                # backtrack to try all other options
                col.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)
                board[r][c] = '.'


        dfs(0) # star from first row and try to expand to past last row, means valid solution
        return res