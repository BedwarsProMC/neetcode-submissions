class TrieNode:
    def __init__(self):
        self.children = {} # char -> TrieNode
        self.is_end = False

class WordDictionary:
    # Space: O(t), t = number of TrieNodes (<= total chars of all added words)


    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        # Time: O(L), Space: O(L) new nodes worst case
        cur = self.root

        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.is_end = True
        

    def search(self, word: str) -> bool:
        # Time: O(26^2 * L) = O(L), given at most 2 dots
        #       (general case: O(t), each node visited at most once)
        # Space: O(dots + 1) recursion depth, so O(1) here, O(L) worst case

        def dfs(j, cur): # returns if can get to end of word from cur starting at word[j:]
            for i in range(j, len(word)):
                c = word[i]

                if c == '.':
                    for child in cur.children.values():
                        if dfs(i + 1, child):
                            return True

                    return False
                else:
                    if c not in cur.children:
                        return False
                    cur = cur.children[c]
            return cur.is_end

        return dfs(0, self.root)

        
