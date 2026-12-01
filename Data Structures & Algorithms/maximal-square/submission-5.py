class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        # brute force - lots of loops


        # top down memo
        # Time: O(m * n)
        # Space: O(m * n)
        # ROWS, COLS = len(matrix), len(matrix[0])
        # memo = {} # (i, j) -> max square side length from (i, j)

        # def dfs(i, j): 
        #     if i >= ROWS or j >= COLS:
        #         return 0
            
        #     if (i, j) in memo:
        #         return memo[(i, j)]
            
        #     if matrix[i][j] == '0':
        #         res = 0
        #     else:
        #         res = 1 + min(dfs(i + 1, j), dfs(i, j + 1), dfs(i + 1, j + 1))

        #     memo[(i, j)] = res
        #     return res

        # best = 0
        # for i in range(ROWS):
        #     for j in range(COLS):
        #         best = max(best, dfs(i, j))
        # return best * best


        # bottom up
        # Time: O(m * n)
        # Space: O(m * n)
        # m, n = len(matrix), len(matrix[0])
        # dp = [[0] * (n + 1) for _ in range(m + 1)]

        # best = 0
        # for i in range(m - 1, -1, -1):
        #     for j in range(n - 1, -1, -1):
        #         if matrix[i][j] == '1':
        #             dp[i][j] = 1 + min(dp[i][j + 1], dp[i + 1][j], dp[i + 1][j + 1])
        #             best = max(best, dp[i][j])
        # return best * best

        # bottom up optimised space
        # Time: O(m * n)
        # Space: O(n)

        m, n = len(matrix), len(matrix[0])
        prev = [0] * (n + 1)

        best = 0
        for i in range(m - 1, -1, -1):
            cur = [0] * (n + 1)
            for j in range(n - 1, -1, -1):
                if matrix[i][j] == '1':
                    cur[j] = 1 + min(cur[j + 1], prev[j], prev[j + 1])
                    best = max(best, cur[j])

            prev = cur

        return best * best
 

