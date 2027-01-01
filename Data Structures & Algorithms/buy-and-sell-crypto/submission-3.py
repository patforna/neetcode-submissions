class Solution:
    # idea:
    # - one pass from left to right
    # - remember min price seen so far
    # - compute max profit at current price
    # - track global max
    def maxProfit(self, prices: List[int]) -> int:
        
        mn = float("inf")
        mx = float("-inf")
        for p in prices:
            mn = min(mn, p)
            mx = max(mx, p - mn)

        return mx