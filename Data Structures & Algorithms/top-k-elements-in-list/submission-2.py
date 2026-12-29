class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = {}

        for num in nums:
            freqs[num] = freqs.get(num,0) + 1
        
        heap = []
        for num in freqs:
            if len(heap) == k:
                if freqs[num] > heap[0][0]:
                    heapq.heappop(heap)
                    heapq.heappush(heap, (freqs[num], num))
            else:
                heapq.heappush(heap, (freqs[num], num))
        
        return [f[1] for f in heap]

                    
