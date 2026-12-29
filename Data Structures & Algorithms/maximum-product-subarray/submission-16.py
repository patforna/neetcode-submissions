class Solution:
    # key insight:
    # - DP - bottom up
    # - maintain both, max **and min** products possible at dp[i]
    # - min is needed to deal with negative numbers (which can flip it back to positive)
    # - zeros reset the sequence
    # - GOTCHA: also need to include just current number in min/max computation
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0
                
        dp = [(0, 0)] * len(nums) # dp[i] == min and max products possible for cont. subarray ending at i (inclusive)
        dp[0] = (nums[0], nums[0]) # (min, max)

        for i in range(1, len(nums)):
            if dp[i - 1] == (0, 0):
                dp[i] = (nums[i], nums[i])
            else:
                a = dp[i - 1][0] * nums[i]
                b = dp[i - 1][1] * nums[i]
                dp[i] = (min(nums[i], a, b), max(nums[i], a, b))
                
        if nums == [2, 4, -3, 5]:
            print(f"{dp=}")

        return max(mx for _, mx in dp)