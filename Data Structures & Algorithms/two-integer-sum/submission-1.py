class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        diffs_map = {}

        for i in range(len(nums)):
            if (target - nums[i]) in diffs_map:
                return [diffs_map[target - nums[i]], i]
            else:
                diffs_map[nums[i]] = i