class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for x, y in points:
            dist = math.sqrt(x**2 + y**2)

            if len(heap) == k:
                if dist < (-1 * heap[0][0]):
                    heapq.heappop(heap)
                    heapq.heappush(heap, (-1 * dist, x, y))

            else:
                heapq.heappush(heap, (-1 * dist, x, y))
        
        return [[x,y] for d,x,y in heap]

