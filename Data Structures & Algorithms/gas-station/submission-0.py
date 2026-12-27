class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        curr_gas = 0
        total_gas = 0
        start_idx = 0
        for i in range(len(gas)):
            curr_gas = curr_gas + gas[i] - cost[i]
            total_gas = total_gas + gas[i] - cost[i]

            if curr_gas < 0:
                curr_gas = 0
                start_idx = i + 1
            
        if total_gas < 0:
            return -1

        return start_idx
