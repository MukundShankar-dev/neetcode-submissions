class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        queue = deque()
        visited = set()
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        res = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    queue.append((r,c))
                    visited.add((r,c))
                    while queue:
                        for i in range(len(queue)):
                            r,c = queue.popleft()

                            for dr, dc in directions:
                                if r+dr < 0 or c+dc < 0 or r+dr >= ROWS or c+dc >= COLS or grid[r+dr][c+dc] == "0" or (r+dr, c+dc) in visited:
                                    continue
                            
                                queue.append((r+dr, c+dc))
                                visited.add((r+dr, c+dc))

                    res += 1
        
        return res
