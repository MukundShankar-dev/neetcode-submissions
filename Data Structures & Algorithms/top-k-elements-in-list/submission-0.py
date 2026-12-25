class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnts = {}
        for n in nums:
            if n in cnts:
                cnts[n] += 1
            else:
                cnts[n] = 1

        a = []
        for num, cnt in cnts.items():
            a.append([cnt, num])
        a.sort()

        res = []
        while len(res) < k:
            res.append(a.pop()[1])
        return res