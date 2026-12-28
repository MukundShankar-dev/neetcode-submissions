class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        treasures = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    treasures.append((r,c))
        directions = [[1,0], [0,1], [-1,0], [0,-1]]

        while treasures:
            depth = 0
            for i in range(len(treasures)):
                r,c = treasures.popleft()
                for dr,dc in directions:
                    if r+dr >= 0 and c+dc >= 0 and r+dr < ROWS and c+dc < COLS and grid[r+dr][c+dc] == 2147483647:
                        grid[r+dr][c+dc] = grid[r][c]+1
                        treasures.append((r+dr,c+dc))
        
        return