class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        memo = {}

        def dfs(i, j): # return min ops to change word1[i:] to match word2[j:]

            #if boths words finishes, the base of 0 is just returned by the first if statement

            if i == len(word1):
                # word1 finished, so any operations would be inserting and chars, that word2 still has
                return len(word2) - j

            if j == len(word2):
                # word 2 finishes, so any operation would be removing any remaing chars from word1
                return len(word1) - i


            if (i, j) in memo:
                return memo[(i, j)]

            # if match then dont need any ops, so move onwards
            if word1[i] == word2[j]:
                res = dfs(i + 1, j + 1)
            else:
                # try insert, delete and replace to see which gives min
                # add 1 as using an operation
                res = 1 + min(dfs(i, j + 1), dfs(i + 1, j), dfs(i + 1, j + 1))

            memo[(i, j)] = res
            return res

        return dfs(0, 0)