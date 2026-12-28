class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        def recursive(i, cost, cache):
            if i == 0:
                return cost[0]
            if i == 1:
                return cost[1]
            
            if i in cache:
                return cache[i]

            cache[i] = cost[i] +min(recursive(i-2, cost, cache), recursive(i-1, cost, cache))
            # return cost[i] + min(recursive(i-1, cost), recursive(i-2, cost))
            return cache[i]
        
        cache = {}
        return min(recursive(len(cost)-2, cost, cache), recursive(len(cost)-1, cost, cache))
