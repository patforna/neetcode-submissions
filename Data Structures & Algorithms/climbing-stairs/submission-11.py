from functools import cache

class Solution:
    # recursive solution + caching
    def climbStairsRec(self, n: int) -> int:
        
        @cache
        def climb(i):
            if i <= 1:
                return 1
            
            return climb(i - 1) + climb(i - 2)

        return climb(n)

    # bottom up
    def climbStairs(self, n: int) -> int:
        if n <= 1:
            return 1

        u, v = 1, 1
        for _ in range(2, n + 1):
            u, v = v, u + v

        return v
