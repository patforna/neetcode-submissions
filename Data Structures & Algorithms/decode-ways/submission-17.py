class Solution:
    # dp bottom up
    # dp[i] == num of ways s[:i] can be split up
    # dp[i] == dp[i - 1] if valid digit (1-9) + dp[i - 2] if valid pair (10-26)
    def numDecodings(self, s: str) -> int:
        dp = [0] * (len(s) + 1)
        dp[0] = 1 # base case: empty string => 1

        for i in range(1, len(s) + 1):
            digit = int(s[i - 1])
            if digit > 0:
                dp[i] = dp[i - 1]

            if i > 1:
                pair = int(s[i - 2] + s[i - 1])
                if 10 <= pair <= 26:
                    dp[i] += dp[i - 2]
                
        return dp[-1]

