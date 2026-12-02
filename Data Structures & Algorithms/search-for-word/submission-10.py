class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # m = rows, n = cols, L = len(word)

        # Time: O(m * n * 3^(L))
        # Space: O(L) - max recursion is length of word, also max held in visited set since we remove on backtrack

        ROWS, COLS = len(board), len(board[0])
        # visited = set()

        def dfs(r, c, i): # returns True if word[i:] exists starting from (r, c)
            if i == len(word):
                return True

# (r, c) in visited or \
            if r < 0 or r >= ROWS or \
                c < 0 or c >= COLS or \
                board[r][c] != word[i]:
                return False

            # visited.add((r, c))
            board[r][c] = '#'

            res = dfs(r + 1, c, i + 1) or \
                dfs(r - 1, c, i + 1) or \
                dfs(r, c + 1, i + 1) or \
                dfs(r, c - 1, i + 1)

            # visited.remove((r, c))
            board[r][c] = word[i]

            return res

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True

        return False