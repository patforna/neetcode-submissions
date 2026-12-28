from functools import cache

class Solution:
    # thoughts/ideas:
    # - greedy / recursive
    # - use largest possible coin, then recursively call on remaining amount
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        # coins.sort(reverse=True)
        # def change(amount):
        #     if amount <= 0:
        #         return 0

        #     for coin in coins:
        #         if coin <= amount:
        #             if (count := change(amount - coin)) != -1:
        #                 return 1 + count

        #     return -1
        
        # return change(amount)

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

            return -1 if min_coins == float("inf") else min_coins

        return dfs(amount)
            
