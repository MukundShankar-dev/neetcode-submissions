class Solution:
    def jump(self, nums: List[int]) -> int:
        arr = [float('inf')] * len(nums)
        arr[0] = 0
        max_pos = -1

        for i in range(len(nums)):

            for j in range(max_pos+1, min(i+nums[i]+1, len(nums))):
                arr[j] = min(arr[j], arr[i] + 1)

            max_pos = max(max_pos, i+nums[i])
        
        return arr[-1]