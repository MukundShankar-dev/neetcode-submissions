"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        intervals.sort(key=lambda k: k.start)
        
        end_times = [intervals[0].end]  # this should be a minHeap, not a list...
        num_rooms = 1

        for i in range(1, len(intervals)):
            if intervals[i].start >= end_times[0]: # instead of [-1] we should use .view() or something
                heapq.heappop(end_times)
            else:
                num_rooms += 1
            # end_times.add(intervals[i].end)
            heapq.heappush(end_times, intervals[i].end)

        return num_rooms