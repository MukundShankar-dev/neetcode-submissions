class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # nums.sort()
        # return nums[-k]
        # heap = [num for num in nums]
        # heapq.heapify(heap)

        # while len(heap) > k:
        #     heapq.heappop(heap)
        
        # return heap[0]
        heap = []
        for num in nums:
            if len(heap) < k:
                heapq.heappush(heap, num)
                continue
            else:
                if num > heap[0]:
                    heapq.heappop(heap)
                    heapq.heappush(heap, num)
        
        return heap[0]
