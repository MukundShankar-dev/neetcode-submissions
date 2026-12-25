class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Brute force
        # for row in matrix:
        #     for col in row:
        #         if col == target:
        #             return True
        # return False

        # Staircase Search
        # for row in matrix:
        #     if row[-1] == target:
        #         return True
        #     if row[-1] < target:
        #         continue
        #     if row[0] > target:
        #         return False
        #     l = 0
        #     r = len(row) - 1
        #     while l <= r:
        #         idx = (l + r) // 2
        #         if row[idx] == target:
        #             return True
        #         if row[idx] < target:
        #             l = idx + 1
        #         else:
        #             r = idx - 1
            
        # return False

        # Binary search
        # top = 0
        # bottom = len(matrix) - 1
        
        # while top <= bottom:
        #     row = (top + bottom) // 2
        #     if matrix[row][-1] < target:
        #         top = row + 1
        #     elif matrix[row][0] > target:
        #         bottom = row - 1    
        #     else:
        #         break
        
        # if not (top <= bottom):
        #     return False
        # row = (top + bottom) // 2
        # l = 0
        # r = len(matrix[0]) - 1
        # while l <= r:
        #     idx = (l + r) // 2
        #     if matrix[row][idx] < target:
        #         l = idx + 1
        #     elif matrix[row][idx] > target:
        #         r = idx - 1
        #     else:
        #         return True
        # return False

        # Binary Search (one pass):
        ROWS, COLS = len(matrix), len(matrix[0])

        l, r = 0, ROWS * COLS - 1
        while l <= r:
            idx = (l + r) // 2
            row, col = idx // COLS, idx % COLS
            if target > matrix[row][col]:
                l = idx + 1
            elif target < matrix[row][col]:
                r = idx - 1
            else:
                return True
        return False

        
