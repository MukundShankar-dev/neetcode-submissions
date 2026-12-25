class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            idx = (l + r) // 2
            if nums[idx] == target:
                return idx
            
            if nums[l] <= nums[idx]:
                if nums[idx] < target or nums[l] > target:
                    l = idx + 1
                else:
                    r = idx - 1
            
            else:
                if target < nums[idx] or target > nums[r]:
                    r = idx - 1
                else:
                    l = idx + 1
            
        return -1
            
