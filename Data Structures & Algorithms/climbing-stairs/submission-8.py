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
        dp = [1, 1]
        for i in range(2, n + 1):
            dp.append(dp[i - 1] + dp[i - 2])

        return dp[n]
