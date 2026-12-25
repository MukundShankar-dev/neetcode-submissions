class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # buy low sell high
        buy_idx = 0
        best_profit = 0

        for i in range(len(prices)):
            if prices[i] < prices[buy_idx]:
                buy_idx = i

            if prices[i] - prices[buy_idx] > best_profit:
                best_profit = prices[i] - prices[buy_idx]
        
        return max(0, best_profit)