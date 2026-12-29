class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx_map = {}
        
        for i in range(len(nums)):
            num = nums[i]
            if target - num in idx_map:
                return [idx_map[target - num], i]
            idx_map[num] = i

        return
