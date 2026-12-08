class Solution:
    def partition(self, s: str) -> List[List[str]]:

        # same time complexity just doesnt recompute palindromes so intheory is faster    
        res = []
        cur = []


        n = len(s)
        dp = [[False] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                length = j - i + 1
                dp[i][j] = s[i] == s[j] and (length <= 3 or dp[i + 1][j - 1])

        def dfs(i): # finds all parts from string index i onwards
            if i >= len(s):
                res.append(cur.copy())
                return

            for j in range(i, len(s)):

                if dp[i][j]:
                    cur.append(s[i:j+1])
                    dfs(j + 1)
                    cur.pop()

        dfs(0)
        return res
