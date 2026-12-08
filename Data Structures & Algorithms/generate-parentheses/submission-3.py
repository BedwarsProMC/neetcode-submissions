class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(opened, closed, path):
            # for n bracket pairs we will have total 2n brackets
            if len(path) == 2 * n:
                res.append(path)
                return

            if opened < n:
                # cur.append('(')
                dfs(opened + 1, closed, path + '(')
                # cur.pop()

            if closed < opened:
                # cur.append(')')
                dfs(opened, closed + 1, path + ')')
                # cur.pop()

        dfs(0, 0, '')
        return res

        # res = []

        # def dfs(opened, closed, cur):
        #     # for n bracket pairs we will have total 2n brackets
        #     if len(cur) == 2 * n:
        #         res.append(''.join(cur))
        #         return

        #     if opened < n:
        #         cur.append('(')
        #         dfs(opened + 1, closed, cur)
        #         cur.pop()

        #     if closed < opened:
        #         cur.append(')')
        #         dfs(opened, closed + 1, cur)
        #         cur.pop()

        # dfs(0, 0, [])
        # return res