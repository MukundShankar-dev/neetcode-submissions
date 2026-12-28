class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost) == 1:
            return cost[0]
        if len(cost) == 2:
            return min(cost[0], cost[1])

        min_cost = [cost[0], cost[1]]

        for i in range(2, len(cost)):
            tmp = min_cost[1]
            min_cost[1] = min(cost[i] + min_cost[0], cost[i] + min_cost[1])
            min_cost[0] = tmp
        
        return min(min_cost[1], min_cost[0])
