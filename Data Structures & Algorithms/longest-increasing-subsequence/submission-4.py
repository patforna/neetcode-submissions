class Solution:
    # key insights:
    # - use DP - bottom up
    # - dp[i] == the longest LIS **that ends** at i
    # - for each i, check all the previously computed values -> O(n^2)
    #   - find the max from the ones that can be used to form an increasing sequence
    # GOTCHA: dp[i] is **not** the longest one overall
    def lengthOfLIS(self, nums: List[int]) -> int:

        dp = [1] * len(nums) # base case is 1 - trivially true

        for i in range(1, len(nums)):
            for j in range(0, i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        
        return max(dp)