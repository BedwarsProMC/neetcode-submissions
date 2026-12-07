class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(cur, used):
            if len(cur) == len(nums):
                res.append(cur.copy())
                return

            for n in nums:
                if n in used:
                    continue

                cur.append(n)
                used.add(n)
                dfs(cur, used)
                cur.pop()
                used.remove(n)
        
        dfs([], set())
        return res