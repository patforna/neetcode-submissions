class Solution:
    # key insight:
    # - DP - bottom up
    # - maintain both, max **and min** products possible at dp[i]
    # - min is needed to deal with negative numbers (which can flip it back to positive)
    # - zeros reset the sequence - GOTCHA: is handled implicitly
    # - GOTCHA: also need to include just current number in min/max computation
    # - NOTE: we could reduce to O(1) space as we only ever need access to dp[i - 1], which we could just store in a variable instead. Not done here, as it makes the code a bit less obvious.
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0
                
        dp = [(nums[0], nums[0])] # dp[i] == (min, max) products possible for cont. subarray ending at i (inclusive)

        for i in range(1, len(nums)):
            a = dp[i - 1][0] * nums[i]
            b = dp[i - 1][1] * nums[i]
            dp.append((min(nums[i], a, b), max(nums[i], a, b))) # GOTCHA: include nums[i] as they could also be min/max
                
        return max(mx for _, mx in dp)