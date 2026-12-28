class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-x for x in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            x, y = -1 * heapq.heappop(heap), -1 * heapq.heappop(heap)
            if x > y:
                heapq.heappush(heap, -1 * (x - y))
            elif y > x:
                heapq.heappush(heap, -1 * (y - x))
            else:
                continue
        
        if len(heap) == 0:
            return 0
        
        return -1 * heap[0]