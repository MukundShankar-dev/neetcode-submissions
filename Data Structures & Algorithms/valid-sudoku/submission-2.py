class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = {}
        cols = {}
        grids = {}

        for r in range (9):
            rows[r] = []
            for c in range(9):
                if c not in cols:
                    cols[c] = []
                gridRow = r // 3
                gridCol = c // 3
                if (gridRow, gridCol) not in grids:
                    grids[(gridRow, gridCol)] = []
                elem = board[r][c]
                if elem == ".":
                    continue
                else:
                    if elem in rows[r]:
                        return False
                    rows[r].append(elem)
                    if elem in cols[c]:
                        return False
                    cols[c].append(elem)
                    if elem in grids[(gridRow, gridCol)]:
                        return False
                    grids[(gridRow, gridCol)].append(elem)
        return True
                
