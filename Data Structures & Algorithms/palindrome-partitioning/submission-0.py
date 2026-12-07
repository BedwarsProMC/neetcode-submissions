class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res = [] # 2D array of valid partitions
        def dfs(j, i , cur): # checks s[j:i] to see if is palindrome
            # BASE CASE: finished string and both j and i equal at end
            # both at end so have COMPLETED partitions in cur
            if i == len(s) and j == i:
                res.append(cur.copy())
                return

            # BASE CASE: hit end of string but not both i and j at end so 
            # INCOMPLETE partitioning
            if i == len(s):
                return

            # RECURSIVE CASE:

            # if substring s[j:i] is palindrome then we CUT IT, by adding
            # to the cur parts array and then we continue exploring so
            # move both indexes past i
            if self.isPalin(s, j, i):
                cur.append(s[j:i + 1]) # add valid substring pal to parts array
                dfs(i + 1, i + 1, cur) # recurse
                cur.pop() # backtrack

            # we also try extending the string by moving i along one
            # to build all possible substrings to test.
            dfs(j, i + 1, cur)

        dfs(0, 0, [])
        return res

    def isPalin(self, s, j, i) -> bool:
        l = j
        r = i

        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True


