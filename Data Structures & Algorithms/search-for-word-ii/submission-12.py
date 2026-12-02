class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None  # full word stored at its end node

    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = word

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            root.addWord(word)

        ROWS, COLS = len(board), len(board[0])
        res = []

        def dfs(r, c, parent):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                return
            ch = board[r][c]
            if ch not in parent.children:  # also catches '#' (visited)
                return

            node = parent.children[ch]
            if node.word:
                res.append(node.word)
                node.word = None  # don't find it again

            board[r][c] = '#'
            dfs(r + 1, c, node)
            dfs(r - 1, c, node)
            dfs(r, c + 1, node)
            dfs(r, c - 1, node)
            board[r][c] = ch

            if not node.children and not node.word:
                del parent.children[ch]  # prune dead branch

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root)
        return res