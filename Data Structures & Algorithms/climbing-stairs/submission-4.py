# class Solution:
#     def climbStairs(self, n: int) -> int:        
#         def recursive(n):
#             if n <= 2:
#                 return n
#             return recursive(n-1) + recursive(n - 2)
        
#         return recursive(n)

# class Solution:
#     def climbStairs(self, n: int) -> int:        
#         def memoization(n, cache):
#             if n <= 2:
#                 return n
#             if n in cache:
#                 return cache[n]
#             cache[n] = memoization(n-1,cache) + memoization(n-2,cache)
#             return cache[n]
        
#         return memoization(n,{})

# class Solution:
#     def climbStairs(self, n: int) -> int:        
#         def recursive(n):
#             if n <= 2:
#                 return n
#             return recursive(n-1) + recursive(n - 2)
        
#         return recursive(n)

class Solution:
    def climbStairs(self, n: int) -> int:        
        if n <= 2:
            return n
        
        init = [1,2]
        for i in range(n-2):
            tmp = init[1]
            init[1] += init[0]
            init[0] = tmp
        
        return init[1]

