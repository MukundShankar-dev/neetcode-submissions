class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res, done = [], 0

        for i in intervals:
            # curr > newInterval
            if  i[1] < newInterval[0]:
                res.append(i)
                continue
            # curr < newInterval
            if i[0] > newInterval[1]:
                if not done:
                    res.append(newInterval)
                    done = 1
                res.append(i)
                continue
            # There is an overlap
            newInterval = [min(newInterval[0], i[0]), max(newInterval[1], i[1])]
        
        if not done:
            res.append(newInterval)
        
        return res