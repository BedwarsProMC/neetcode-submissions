class TrieNode:
    def __init__(self):
        self.children = {} # char -> TrieNode
        self.is_end = False

    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_end = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            root.addWord(word)

        ROWS, COLS = len(board), len(board[0])
        res, visit = set(), set()

        def dfs(r, c, node, word):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or (r,c) in visit or board[r][c] not in node.children:
                return

            node = node.children[board[r][c]]
            word += board[r][c]

            if node.is_end:
                res.add(word)

            visit.add((r, c))

            dfs(r + 1, c, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r, c - 1, node, word)

            visit.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, '')
        return list(res)
        