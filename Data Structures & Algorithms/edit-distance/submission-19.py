class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Time:  O(3^(m + n))
        # Space: O(m + n)

        # memo = {} # (i, j) -> returns num ops to make word1[i:] into word2[j:]

        # def dfs(i, j): # returns num ops to make word1[i:] into word2[j:]
        #     if i == len(word1):
        #         return len(word2) - j

        #     if j == len(word2):
        #         return len(word1) - i

        #     if (i, j) in memo:
        #         return memo[(i, j)]

        #     if word1[i] == word2[j]:
        #         res = dfs(i + 1, j + 1)
        #     else:
        #         res = 1 + min(dfs(i, j + 1),
        #                         dfs(i + 1, j + 1), 
        #                         dfs(i + 1, j))
        #     memo[(i, j)] = res
        #     return res

        # return dfs(0, 0)

        # bottom up
        # Time: O(m * n)
        # Space: O(m * n)

        # m, n = len(word1), len(word2)

        # dp = [[float('inf')] * (n + 1) for _ in range(m + 1)]

        # for i in range(m + 1):
        #     dp[i][n] = m - i

        # for j in range(n + 1):
        #     dp[m][j] = n - j
        
        # for i in range(m - 1, -1, -1):
        #     for j in range(n - 1, -1, -1):
        #         if word1[i] == word2[j]:
        #             dp[i][j] = dp[i + 1][j + 1]
        #         else:
        #             dp[i][j] = 1 + min(dp[i][j + 1], dp[i + 1][j + 1], dp[i + 1][j])
        
        # return dp[0][0]

        # space optimised bottom up
        # Time: O(m * n)
        # Space: O(n)

        # start as bottom row
        m, n = len(word1), len(word2)

        if m < n:
            n, m = m, n
            word2, word1 = word1, word2

        dp = [n - j for j in range(n + 1)]

        for i in range(m - 1, -1, -1):
            # diag = dp[i + 1]
            
            cur = [0] * (n + 1)
            cur[n] = m - i

            for j in range(n - 1, -1, -1):
                if word1[i] == word2[j]:
                    cur[j] = dp[j + 1]
                else:
                    cur[j] = 1 + min(cur[j + 1], dp[j], dp[j + 1])
            
            dp = cur

        return dp[0]
                    















