class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # n = len(coins)

        # expomential - should time out
        # Time: O(n^(amount/smallest coin))
        # Space: O(amount/smallest coin)

        # top down memoisation
        # Time: O(amount . n)
        # Space: O(amount)

        # memo = {} # rem -> min num of coins to go from rem to 0

        # def dfs(rem): # returns min coins to go from rem to 0
        #     if rem == 0: # from 0 dont need any more lol
        #         return 0
        #     if rem < 0:
        #         return float('inf')

        #     if rem in memo:
        #         return memo[rem]

        #     best = float('inf')
        #     for c in coins:
        #         best = min(best, dfs(rem - c))

        #     res = 1 + best
        #     memo[rem] = res
        #     return memo[rem]

        # res = dfs(amount)
        # if res == float('inf'):
        #     return -1
        # else:
        #     return res


        # bottom up tabulation DYNAMIC PROGRAMMING
        # Time: O(amount * n)
        # Space: O(amount)
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for a in range(1, amount + 1):
            for c in coins:
                if a - c >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - c])
        res = dp[amount]
        return res if res != amount + 1 else -1

















