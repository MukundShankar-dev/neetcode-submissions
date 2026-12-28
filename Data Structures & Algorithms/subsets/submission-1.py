class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # for num in nums:
        #     for i in range(len(res)):
        #         res.append(res[i] + [num])
        # return res

        res=[]
        def helper(i, subset):
            if i == len(nums):
                res.append(subset)
                return
            
            helper(i+1,subset+[nums[i]])
            helper(i+1,subset)
        
        helper(0,[])
        return res

