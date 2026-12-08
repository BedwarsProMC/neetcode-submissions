class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # Time: O()
        # Space: O(n) recursion and cur list never more than dfs tree height which is len(s)

        res = []
        cur = []

        def dfs(i): # find every way to split from index i onwards
            if i >= len(s):
                res.append(cur.copy())
                return
            
            for j in range(i, len(s)):
                if self.isPali(s, i, j):
                    cur.append(s[i:j+1])
                    dfs(j + 1)
                    cur.pop()
        dfs(0)
        return res
    
    def isPali(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True