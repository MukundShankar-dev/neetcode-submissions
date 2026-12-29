class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l_prods = [1] * len(nums)
        r_prods = [1] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                l_prods[i] = 1
            else:
                l_prods[i] = nums[i - 1] * l_prods[i - 1]
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                r_prods[i] = 1
            else:
                r_prods[i] = nums[i + 1] * r_prods[i + 1]
        
        res = []
        for i in range(len(nums)):
            res.append(l_prods[i] * r_prods[i])
        return res