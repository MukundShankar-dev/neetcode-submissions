class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        minC = prices[0]
        for i in range(len(prices)):
            if (prices[i] - minC) > maxP:
                maxP = prices[i] - minC
                # print(f"iteration {i}, maxP = {maxP}")
            minC = min(minC, prices[i])
            # print(f"iteration {i}, minC = {minC}")
        
        return maxP
