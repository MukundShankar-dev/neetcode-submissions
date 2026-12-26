class Solution:
    def canJump(self, nums: List[int]) -> bool:
        max_pos = 0
        for i in range(len(nums)):
            if i == len(nums) - 1 or max_pos >= len(nums):
                return True
            max_pos = max(max_pos, nums[i] + i)
            if max_pos == i:
                return False
        return True
        