class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Time: O(n * 4^n) - O(4^n) nodes, up to O(n) work each
        # Space: O(n) recursion stack + cur (output not counted)

        digitToChars = {'2': 'abc', 
                        '3': 'def',
                        '4': 'ghi',
                        '5': 'jkl',
                        '6': 'mno',
                        '7': 'pqrs',
                        '8': 'tuv',
                        '9': 'wxyz',
                        }
        if not digits: return []

        res = []
        def dfs(i, cur):  # backtracks from digits[i] onwards
            if i >= len(digits):
                res.append(''.join(cur))
                return
            
            digit = digits[i]
            for char in digitToChars[digit]:
                cur.append(char)
                dfs(i + 1, cur)
                cur.pop()

        dfs(0, [])
        return res