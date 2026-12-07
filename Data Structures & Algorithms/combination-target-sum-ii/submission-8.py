class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        res = []
        def dfs(i, total, cur):
            if total == target:
                res.append(cur.copy())
                return

            if i >= len(candidates) or total > target:
                return

            # take and move
            cur.append(candidates[i])
            dfs(i + 1, total + candidates[i], cur)
            cur.pop()

            # move past and duplicates
            while i < len(candidates) - 1 and candidates[i] == candidates[i + 1]:
                i += 1
                
            # skip and move
            dfs(i + 1, total, cur)

        dfs(0, 0, [])
        return res
