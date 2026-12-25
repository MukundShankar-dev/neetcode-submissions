class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        num_piles = len(piles)
        l, r = 1, max(piles)
        res = r

        while l <= r:
            k = (l + r) // 2
            hrs = 0
            for i in piles:
                hrs += math.ceil(float(i) / k)
            if hrs <= h:
                res = k
                r = k - 1
            else:
                l = k + 1
        return res
