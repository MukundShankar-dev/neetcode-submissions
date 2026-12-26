class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        res = [intervals[0]]
        i = 1
        res_counter = 0

        while i < len(intervals):
            if intervals[i][0] <= res[res_counter][1]:
                res[res_counter] = [min(res[res_counter][0], intervals[i][0]), max(res[res_counter][1], intervals[i][1])]
            else:
                res.append(intervals[i])
                res_counter += 1
            i += 1
            
        return res