# @Claude - if we encounter a zero that is not part of 10 or 20, is there even a point in continuing? wouldn't it be all zeros then? e.g. [12001]?

class Solution:
    # thoughts/ideas:
    # dp - bottom up
    # dp[i] = ways to decode word ending at i (exclusive)
    def numDecodings(self, s: str) -> int:
        dp = [0] * (len(s) + 1)
        dp[0] = 1 # empty string -> base case -> 1

        for i in range(1, len(s) + 1):
            if int(s[i - 1]) > 0:
                dp[i] = dp[i - 1]
            
            if i >= 2 and 10 <= int(s[i - 2] + s[i - 1]) <= 26:
                dp[i] += dp[i - 2]
            
        return dp[-1]



# 9999

# 129 -> 1 2 9 or 12 9

        