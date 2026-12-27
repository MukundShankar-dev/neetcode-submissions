class Solution:
    def jump(self, nums: List[int]) -> int:
        # arr = [float('inf')] * len(nums)
        # arr[0] = 0
        max_pos = 0
        current_end = 0
        jumps_needed = 0

        for i in range(len(nums) - 1):
            max_pos = max(max_pos, i + nums[i])
            
            if i == current_end:
                jumps_needed += 1
                current_end = max_pos

            # for j in range(max_pos+1, min(i+nums[i]+1, len(nums))):
                # arr[j] = arr[i] + 1
            # max_pos = max(max_pos, i+nums[i])
        
        return jumps_needed