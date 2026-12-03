class TrieNode:
    def __init__(self):
        self.children = {} # char -> TrieNode
        self.word = None # None = not word, str = complete word itself

    def add_word(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = word

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # t = longest word length
        # s = sum of all lengths in word

        # Time: O(s + m * n * 4 * 3^(t-1))
        # Space: O(s + t) # s for trie itself, t for recursion stack as can go longest word deep in the trie, but s is always more significant since t <= s

        root = TrieNode()
        for word in words:
            root.add_word(word)
        
        ROWS, COLS = len(board), len(board[0])
        res = []

        def dfs(r, c, parent):
            # recursively search starting from (r, c) comparing board[r][c] to the trie starting from node parent
            # allows us to search all words at once by moving along their prefixes

            # base case: out of bounds or no word in out trie has prefix with this char
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or board[r][c] not in parent.children:
                return
            
            node = parent.children[board[r][c]]
            if node.word:
                res.append(node.word)
                node.word = None

            tmp = board[r][c]
            board[r][c] = '#'

            dfs(r + 1, c, node)
            dfs(r - 1, c, node)
            dfs(r, c + 1, node)
            dfs(r, c - 1, node)

            board[r][c] = tmp

            if not node.children and not node.word:
                del parent.children[board[r][c]]

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root)
        return res
