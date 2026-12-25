class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Brute force
        # for row in matrix:
        #     for col in row:
        #         if col == target:
        #             return True
        # return False

        for row in matrix:
            if row[-1] == target:
                return True
            if row[-1] < target:
                continue
            if row[0] > target:
                return False
            l = 0
            r = len(row) - 1
            while l <= r:
                idx = (l + r) // 2
                if row[idx] == target:
                    return True
                if row[idx] < target:
                    l = idx + 1
                else:
                    r = idx - 1
            
        return False
