class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # brute force
        # time: O( (m * n) * (m + n) ) for each cell can iterate m + n to fill a row and col with zeros
        # space: O(m * n) - makes new board and updates all rows cols as finds zeros

        # optimised
        # time: O(m * n)
        # space: O(m + n)
        # m  = len(matrix)
        # n = len(matrix[0])
        
        # rows = set()
        # cols = set()

        # for i in range(m):
        #     for j in range(n):
        #         if matrix[i][j] == 0:
        #             rows.add(i)
        #             cols.add(j)
        

        # for i in range(m):
        #     for j in range(n):
        #         if i in rows or j in cols:
        #             matrix[i][j] = 0

        # optimised space
        # time: O(m * n)
        # space: O(1)
        ROWS, COLS = len(matrix), len(matrix[0])
        
        # first pass to record what rows and cols need to be set to zero. stored in first row and col
        # 2 pointers for the 0, 0 that would otherwise compete
        firstRowZeros = False
        firstColZeros = False
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:

                    if r == 0:
                        firstRowZeros = True
                    if c == 0:
                        firstColZeros = True
                    matrix[0][c] = 0
                    matrix[r][0] = 0

        # update the inner rows if they are in a row or col that has a zero in first row or col
        for r in range(1, ROWS):
            for c in range(1, COLS):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0

        # now can update the first row or col if needs to be set to zero, since we have used the flags so can overwrite them now
        if firstRowZeros:
            for c in range(COLS):
                matrix[0][c] = 0
        
        if firstColZeros:
            for r in range(ROWS):
                matrix[r][0] = 0
