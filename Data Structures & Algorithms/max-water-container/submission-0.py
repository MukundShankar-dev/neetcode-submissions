class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # We want:
        # nums[i], nums[j] where j > i
        # and sum of elems nums[i::j] is maximized

        # pointer l
        # pointer r
        best = 0
        l = 0
        r = len(heights) - 1

        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            best = max(best, area)

            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        
        return best

            

        