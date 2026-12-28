# class Solution:
#     def climbStairs(self, n: int) -> int:        
#         def recursive(n):
#             if n <= 2:
#                 return n
#             return recursive(n-1) + recursive(n - 2)
        
#         return recursive(n)

class Solution:
    def climbStairs(self, n: int) -> int:        
        def memoization(n, cache):
            if n <= 2:
                return n
            if n in cache:
                return cache[n]
            
            # cache[n-1] = memoization(n-1, cache)
            # cache[n-2] = memoization(n-2, cache)
            # return memoization(n-1) + memoization(n - 2)
            # return cache[n-1] + cache[n-2]
            cache[n] = memoization(n-1,cache) + memoization(n-2,cache)
            return cache[n]
        
        return memoization(n,{})
