class Solution:
    # dp - bottom up
    # maintain min/max as negative numbers can flip a min to a max
    # dp[i] = min/max of a subarray **ENDING AT s[i]** (inclusive)
    def maxProduct(self, nums: List[int]) -> int:        
        dp = [(nums[0], nums[0])]

        for i in range(1, len(nums)):
            cur = nums[i]
            prev = dp[i - 1]
            if prev == (0, 0):
                dp.append((cur, cur)) # prev zero resets sequence
                continue

            a = prev[0] * cur
            b = prev[1] * cur
            dp.append((min(cur, a, b), max(cur, a, b)))
        
        return max(mx for _, mx in dp)

# nums= 2  4   -3     5
# mn    2  4  -24  -120 
# mx    2  8   -3   -15