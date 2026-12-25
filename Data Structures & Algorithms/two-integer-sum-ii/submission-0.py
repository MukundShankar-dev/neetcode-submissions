class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        indices = {}
        
        for idx in range(len(numbers)):
            num = numbers[idx]
            if target - num in indices:
                return [indices[target - num]+1, idx+1]
            indices[num] = idx
        
        return [0,0]
