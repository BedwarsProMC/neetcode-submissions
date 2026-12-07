class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        

        # Time: O(n * 2^(n))
        # Space: O(n)

        res = []
        def dfs(i, total, cur):
            if total == target:
                res.append(cur.copy())
                return

            if i >= len(nums) or total > target:
                return

            # take and stay
            cur.append(nums[i])
            dfs(i, total + nums[i], cur)
            cur.pop()

            # skip and move
            dfs(i + 1, total, cur)

        dfs(0, 0, [])
        return res

