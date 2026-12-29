class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        def is_valid(lst):
            lst = [x for x in lst if x != "."]
            return len(lst) == len(set(lst))
        
        cols = [["."] * 9 for _ in range(9)]
        for i in range(9):
            for j in range(9):
                cols[i][j] = board[j][i]
        
        grid_coords = [[0,3,0,3], [0,3,3,6], [0,3,6,9],
                [3,6,0,3], [3,6,3,6], [3,6,6,9],
                [6,9,0,3], [6,9,3,6], [6,9,6,9]]
        
        grids = [[] for _ in range(9)]
        for i in range(9):
            for row in range(grid_coords[i][0], grid_coords[i][1]):
                for col in range(grid_coords[i][2], grid_coords[i][3]):
                    grids[i].append(board[row][col])
        
        for i in range(9):
            if not (is_valid(board[i]) and is_valid(cols[i]) and is_valid(grids[i])):
                return False
        return True