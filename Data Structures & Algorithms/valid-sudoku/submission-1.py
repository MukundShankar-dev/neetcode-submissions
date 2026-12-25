class Solution:
    def rowCheck(self, board, i):
        row = board[i]
        seenNums = []
        for num in row:
            if num in seenNums:
                return False
            if num != ".":
                seenNums.append(num)
        return True
    
    def colCheck(self, board, j):
        seenNums = []
        for i in range(9):
            num = board[i][j]
            if num in seenNums:
                return False
            if num != ".":
                seenNums.append(num)
        return True

    def gridCheck(self, board, i_range, j_range):
        seenSet = []
        for i in range(i_range[0], i_range[1]):
            for j in range(j_range[0], j_range[1]):
                num = board[i][j]
                if num in seenSet:
                    return False
                elif num != ".":
                    seenSet.append(num)
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(len(board)):
            if not self.rowCheck(board, row):
                return False
            if not self.colCheck(board, row):
                return False
        if not self.gridCheck(board, (0,3), (0,3)):
            return False
        if not self.gridCheck(board, (0,3), (3,6)):
            return False
        if not self.gridCheck(board, (0,3), (6,9)):
            return False
        if not self.gridCheck(board, (3,6), (0,3)):
            return False
        if not self.gridCheck(board, (3,6), (3,6)):
            return False
        if not self.gridCheck(board, (3,6), (6,9)):
            return False
        if not self.gridCheck(board, (6,9), (0,3)):
            return False
        if not self.gridCheck(board, (6,9), (3,6)):
            return False
        if not self.gridCheck(board, (6,9), (6,9)):
            return False
        return True
        