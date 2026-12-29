class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # if not nums:
        #     return 0
        # nums.sort()
        # longest = 1
        # curr = 1
        # for i in range(1, len(nums)):
        #     if nums[i] == nums[i-1]:
        #         continue
        #     if nums[i] == nums[i-1] + 1:
        #         curr += 1
        #         longest = max(curr, longest)
        #     else:
        #         curr = 1
        
        # return longest
        res = 0
        cur = 0
        nums_set = set(nums)

        for num in nums_set:
            if num - 1 in nums_set:
                continue
            curr_num = num
            cur = 1
            while curr_num + 1 in nums_set:
                cur += 1
                curr_num += 1
            
            res = max(cur,res)
        
        return res
        
