class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visited = set()
        queue = []
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == word[0]:
                    queue.append((r,c))

        directions = [[0,1], [1,0], [0,-1], [-1,0]]
        def helper(r, c, i, visited):
            if i == len(word):
                return True
            if r < 0 or c < 0 or r == ROWS or c == COLS:
                return False
            if (r,c) in visited or board[r][c] != word[i]:
                return False
            for dr,dc in directions:
                visited.add((r,c))
                if helper(r+dr,c+dc,i+1, visited):
                    return True
                visited.remove((r,c))
            return False
        
        for start_r, start_c in queue:
            if helper(start_r, start_c, 0, set()):
                return True
        return False
        
