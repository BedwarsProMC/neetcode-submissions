class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        # brute force - lots of loops


        # top down memo
        # Time: 
        ROWS, COLS = len(matrix), len(matrix[0])
        memo = {} # (i, j) -> max square side length from (i, j)

        def dfs(i, j): 
            if i >= ROWS or j >= COLS:
                return 0
            
            if (i, j) in memo:
                return memo[(i, j)]
            
            if matrix[i][j] == '0':
                res = 0
            else:
                res = 1 + min(dfs(i + 1, j), dfs(i, j + 1), dfs(i + 1, j + 1))

            memo[(i, j)] = res
            return res

        best = 0
        for i in range(ROWS):
            for j in range(COLS):
                best = max(best, dfs(i, j))
        return best * best