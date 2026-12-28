class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        fresh = 0
        rotten = deque()
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    fresh += 1
                elif grid[row][col] == 2:
                    rotten.append((row,col))
        
        if fresh == 0:
            return 0

        minutes_elapsed = 0
        dirs = [[0,1],[1,0],[-1,0],[0,-1]]
        while rotten:
            if fresh == 0:
                return minutes_elapsed
            for i in range(len(rotten)):
                r,c = rotten.popleft()
                for dr,dc in dirs:
                    if r+dr >= 0 and c + dc >= 0 and r+dr < ROWS and c+dc < COLS and grid[r+dr][c+dc] == 1:
                        grid[r+dr][c+dc] = 2
                        fresh -= 1
                        rotten.append((r+dr,c+dc))
            minutes_elapsed += 1

        if fresh > 0:
            return -1
        
        return minutes_elapsed