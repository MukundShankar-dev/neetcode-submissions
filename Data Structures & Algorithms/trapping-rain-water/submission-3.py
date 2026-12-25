class Solution:
    def trap(self, height: List[int]) -> int:
        # start with l = 0, r = 2
        # at each step, we want to move l to start of hole
        # r moves to end of hole - where height >= height[l]

        # then l can move to r+1 or something

        if not height:
            return 0

        l, r = 0, len(height) - 1
        leftMax, rightMax = height[l], height[r]
        total = 0

        while l < r:
            if leftMax < rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                total += leftMax - height[l]
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                total += rightMax - height[r]
        return total
