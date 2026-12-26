class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals)
        res = 0
        last_kept = []
        
        for i in range(len(intervals)):
            # current starts after last ends
            if not last_kept:
                last_kept = intervals[i]
                continue
            if intervals[i][0] >= last_kept[1]:
                last_kept = intervals[i]
                continue
            # there is an overlap
            res += 1
            if last_kept[1] > intervals[i][1]:
                last_kept = intervals[i]
        return res
