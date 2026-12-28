class Solution:
    def rob(self, nums: List[int]) -> int:
        best = [0,0]
        for i in range(len(nums)):
            tmp = best[1]
            best[1] = max(best[0] + nums[i], best[1])
            best[0] = tmp

        return max(best[0], best[1])