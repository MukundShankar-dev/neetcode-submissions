class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        res = nums[0]

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break

            idx=(l+r)//2
            res = min(res, nums[idx])

            if nums[l] > nums[idx]:
                r = idx - 1
            elif nums[idx] >= nums[r]:
                l = idx + 1           
            
        return res
