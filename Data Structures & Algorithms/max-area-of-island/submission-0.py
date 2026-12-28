class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[0,1], [1,0], [0,-1], [-1,0]]
        queue = deque()
        visited = set()
        maxArea = 0

        for r in range(ROWS):
            for c in range(COLS):
                if not grid[r][c] or (r,c) in visited:
                    continue
                queue.append((r,c))
                visited.add((r,c))

                area = 1
                while queue:
                    for i in range(len(queue)):
                        row, col = queue.popleft()
                        for dr,dc in directions:
                            if row+dr < 0 or col+dc < 0 or row+dr >= ROWS or col+dc >= COLS or not grid[row+dr][col+dc] or (row+dr, col+dc) in visited:
                                continue
                            queue.append((row+dr, col+dc))
                            visited.add((row+dr, col+dc))
                            area += 1
                maxArea = max(area, maxArea)
        
        return maxArea
                        
