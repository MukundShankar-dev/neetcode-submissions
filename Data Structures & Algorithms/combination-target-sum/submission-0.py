class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        def helper(i, combination, total):
            if total == target:
                res.append(combination)
                return
            if total > target or i == len(nums):
                return
            
            helper(i, combination + [nums[i]], total + nums[i])
            helper(i+1, combination, total)
        
        helper(0,[],0)
        return res
