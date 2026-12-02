class TrieNode:
    def __init__(self):
        self.children = {} # char -> TrieNode
        self.word = None # was self.is_end = False

    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = word # was cur.is_end = True

class Solution:
    # s is sum of lengths of all the words
    # t is the longest word

    # Time: O(s + m * n * 4 * 3^(t-1)) - build trie, loop over board and for each backtrack
    # Space: O(s + t) - trie has s worst case space and recursion stack is longest word as that will be height of trie. but longest word is always <= sum of all word lengths. so O(s) space as more significant.

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            root.addWord(word)

        ROWS, COLS = len(board), len(board[0])
        res = []

        def dfs(r, c, parent):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or board[r][c] not in parent.children:
                return

            node = parent.children[board[r][c]]
            if node.word:
                res.append(node.word)
                node.word = None # found word so unmark it

            tmp = board[r][c]
            board[r][c] = '#' # mark visited

            dfs(r + 1, c, node) # node is parent for next call
            dfs(r - 1, c, node)
            dfs(r, c + 1, node)
            dfs(r, c - 1, node)

            board[r][c] = tmp # revert to its correct value

            # post order as we go back up, prune if node has no children, and not a word itself
            if not node.children and not node.word:
                del parent.children[board[r][c]]

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root)
        return res
        