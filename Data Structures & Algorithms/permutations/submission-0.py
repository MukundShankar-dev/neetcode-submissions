class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def helper(permutation, used):
            if len(used) == len(nums):
                res.append(permutation)
            for i in range(len(nums)):
                if nums[i] not in used:
                    helper(permutation + [nums[i]], used | {nums[i]})
        
    
        helper([], set())
        return res