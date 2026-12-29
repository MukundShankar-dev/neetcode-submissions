class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        cnts = Counter(nums)
        if cnts[0] > 1:
            return [0] * len(nums)
        if cnts[0] == 1:
            res = [0] * len(nums)
            total_prod = 1
            zero_idx = -1
            for i in range(len(nums)):
                if nums[i] != 0:
                    total_prod *= nums[i]
                else:
                    zero_idx = i
            res[zero_idx] = total_prod
            return res
        else:
            total_prod = 1
            for i in range(len(nums)):
                total_prod *= nums[i]
            res = []
            for num in nums:
                res.append(total_prod // num)
            return res
