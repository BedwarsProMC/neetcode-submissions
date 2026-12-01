class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        # EXPONENTIAL SHOULD TIME OUT AND NOT RUN

        # DYNAMIC PROGRAMMING APPROACH TOP DOWN MEMOISATION
        memo = {} # (i, rem) -> returns num combinations

        def dfs(i, rem): # returns num combinations from rem at coins index i until rem hits 0
            if rem == 0:
                return 1
            if rem < 0:
                return 0
            if i == len(coins):
                return 0

            # MEMO IT BROkSI
            if (i, rem) in memo:
                return memo[(i, rem)]

            take = dfs(i, rem - coins[i])
            skip = dfs(i + 1, rem)

            res = take + skip
            memo[(i, rem)] = res
            return res

        return dfs(0, amount)




        