class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_count = 0
        total = 1
        for i in nums:
            if i == 0:
                zero_count += 1
                continue
            total *= i
        
        if zero_count > 1:
            return [0] * len(nums)
        
        else:
            res = []
            if zero_count == 0:
                for i in nums:
                    res.append(total // i)

            else:
                for i in nums:
                    if i == 0:
                        res.append(total)
                    else:
                        res.append(0)
            return res
                         
            

