from functools import cache

class Solution:
    # thoughts/ideas:
    # - greedy / recursive
    # - use largest possible coin, then recursively call on remaining amount
    def coinChange(self, coins: List[int], amount: int) -> int:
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
            
