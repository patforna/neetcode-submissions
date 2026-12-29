from functools import cache

class Solution:
    # thoughts/ideas:
    # - dfs + caching
    def _coinChange(self, coins: List[int], amount: int) -> int:
        @cache
        def dfs(amount):
            if amount < 0:
                return -1
            
            if amount == 0:
                return 0

            min_coins = float("inf")
            for coin in coins:
                res = dfs(amount - coin)
                if res != -1:
                    min_coins = min(min_coins, 1 + res)

            return min_coins if min_coins != float("inf") else -1

        return dfs(amount)

    # bottom up - DP
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        dp = [-1] * (amount + 1) # dp[i] = min nbr of coins to change $i
        dp[0] = 0 # base case: 0 coins to change $0

        for i in range(1, len(dp)):
            for coin in coins: # try each coin - greedy doesn't work here
                remainder = i - coin
                if remainder < 0 or dp[remainder] == -1:
                    continue
                if dp[i] == -1 or dp[remainder] + 1 < dp[i]:
                    dp[i] = dp[remainder] + 1 # found a way (or better way)
                    
        return dp[amount]

# dp = [-1, -1, -1, -1]
# dp = [0, -1, -1, -1]
# i=1, r=-1, dp = [0, -1, -1, -1]
# i=2, r=0, dp = [0, -1, 1, -1]
# i=3, r=1, dp = [0, -1, 1, -1]

