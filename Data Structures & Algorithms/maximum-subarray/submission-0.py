class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        minC = 0
        max_diff = float('-inf')
        prefix_sum = 0
        for i in range(len(nums)):
            prefix_sum += nums[i]

            if prefix_sum - minC > max_diff:
                max_diff = prefix_sum - minC

            if prefix_sum < minC:
                minC = prefix_sum
            
        return max_diff
