class Solution:
    def trap(self, height: List[int]) -> int:
        res = [0] * len(height)
        r_max = 0
        for r in range(len(height)-1,-1,-1):
            r_max = max(r_max, height[r])
            res[r] = r_max
        l_max = 0
        total = 0
        for l in range(len(height)):
            l_max = max(l_max, height[l])
            total += min(l_max, res[l]) - height[l]
        
        return total
        