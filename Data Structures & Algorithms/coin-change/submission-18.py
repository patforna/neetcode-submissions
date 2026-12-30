class Solution:
    # dp - bottom up
    # dp[i] = coins needed to change amount i
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        dp = [-1] * (amount + 1)
        dp[0] = 0 # base case: zero coins to change $0

        for i in range(1, amount + 1):
            for coin in coins:
                rest = i - coin
                if rest < 0 or dp[rest] == -1:
                    continue
                if dp[i] == -1 or dp[rest] + 1 < dp[i]:
                    dp[i] = dp[rest] + 1

        return dp[-1]
                                