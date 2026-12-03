class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # brute force
        # n = len(matrix)
        # res = [[0] * n for _ in range(n)]

        # for i in range(n):
        #     for j in range(n):
        #         res[j][n - 1 - i] = matrix[i][j]
        # matrix[:] = res
        
        # optimal
        # we can see res[j][n - 1 - i] = matrix[i][j]
        # so if reverse grid then matrix[i][j] = matrix[n - 1 - i][j]   
        # then if we transpose the top right triange, then these swap on i and j so matrix matrix[j][n - 1 - i] which is the relation ship we saw from the brute force done in 2 swap stages

        # #reverse
        # matrix.reverse() # matrix[i][j] -> matrix[n - 1 - i][j]   

        # # transpose the diagonals - swaps the item at [i][j] with [j][i]
        # for i in range(len(matrix)):  # then matrix[n - 1 - i][j] -> matrix[j][n - 1 - i]   
        #     for j in range(i + 1, len(matrix)):
        #         matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]


        # tricky pointer one
        n = len(matrix)
        l, r = 0, n - 1
        while l < r:
            for i in range(r - l):
                top, bottom = l, r

                # go backwards in reverse order so only need temp variable of first item we overwrite
                topLeft = matrix[top][l + i]

                # move bottom left to top left
                matrix[top][l + i] = matrix[bottom - i][l]

                # move bottom right to bottom left
                matrix[bottom - i][l] = matrix[bottom][r - i]

                # move top right to bottom right
                matrix[bottom][r - i] = matrix[top + i][r]

                # move top left to top right (replace it)
                matrix[top + i][r] = topLeft

            r -= 1
            l += 1


