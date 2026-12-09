class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # Time: O(m * n) # loop over grid
        # Space: O(m * n) visited set and recursion stack

        ROWS, COLS = len(grid), len(grid[0])
        # visited = set()

        def dfs(r, c): # returns max island area starting from r,c 
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] == 0:
                return 0

            # visited.add((r,c))
            grid[r][c] = 0
            area = dfs(r, c + 1) + \
                    dfs(r, c - 1) + \
                    dfs(r + 1, c) + \
                    dfs(r - 1, c)
            
            return area + 1

        
        best = 0
        for r in range(ROWS):
            for c in range(COLS):
                best = max(best, dfs(r, c))
        return best