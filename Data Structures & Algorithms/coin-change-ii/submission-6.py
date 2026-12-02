class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # n = len(coins)

        # EXPONENTIAL   
        # Time: O(2^(amount/m + n)) # take + skip makes up height
        # Space: O(amount/m + n)

        # DYNAMIC PROGRAMMING APPROACH TOP DOWN MEMOISATION
        # Time: O(amount * n)
        # Space: O(amount * n)

        # memo = {} # (i, rem) -> returns num combinations

        # def dfs(i, rem): # returns num combinations from rem at coins index i until rem hits 0
        #     if rem == 0:
        #         return 1
        #     if rem < 0:
        #         return 0
        #     if i == len(coins):
        #         return 0

        #     # MEMO IT BROkSI
        #     if (i, rem) in memo:
        #         return memo[(i, rem)]

        #     take = dfs(i, rem - coins[i])
        #     skip = dfs(i + 1, rem)

        #     res = take + skip
        #     memo[(i, rem)] = res
        #     return res

        # return dfs(0, amount)

        # dynamic programming bottom up 2D
        # Time: O(amount * n)
        # Space: O(amount * n)

        # n = len(coins)
        # dp = [[0] * (amount + 1) for _ in range(n + 1)]
        # for i in range(n + 1):
        #     dp[i][0] = 1

        # for i in range(n - 1, -1, -1):
        #     coin = coins[i]
        #     for a in range(1, amount + 1):
        #         take = 0
        #         if a - coin >= 0:
        #             take = dp[i][a - coin]
        #         skip = dp[i + 1][a]
        #         dp[i][a] = take + skip
        # return dp[0][amount]

        # dynamic programming bottom up 2D - space optimised
        # Time: O(amount * n)
        # Space: O(amount)

        n = len(coins)
        prev = [0] * (amount + 1)
        prev[0] = 1

        for i in range(n - 1, -1, -1):
            cur = [0] * (amount + 1)
            cur[0] = 1
            for a in range(1, amount + 1):
                cur[a] = prev[a]
                if a - coins[i] >= 0:
                    cur[a] += cur[a - coins[i]]
            prev = cur

        return prev[amount]







        