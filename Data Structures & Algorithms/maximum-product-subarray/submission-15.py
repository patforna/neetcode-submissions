class Solution:
    # key insight:
    # - DP - bottom up
    # - maintain both, max **and min** products possible at dp[i]
    # - min is needed to deal with negative numbers (which can flip it back to positive)
    # - zeros reset the sequence
    def maxProduct(self, nums: List[int]) -> int:
        if not nums:
            return 0
                
        dp = [(0, 0)] * len(nums) # dp[i] == min and max products possible for cont. subarray ending at i (inclusive)
        dp[0] = (nums[0], nums[0]) # (min, max)

        for i in range(1, len(nums)):
            prev_min, prev_max = dp[i - 1]
            if (prev_min, prev_max) == (0, 0):
                dp[i] = (nums[i], nums[i])
            else:
                dp[i] = (min(prev_min * nums[i], prev_max * nums[i], nums[i]), max(prev_min * nums[i], prev_max * nums[i], nums[i]))
                
        if nums == [2, 4, -3, 5]:
            print(f"{dp=}")

        return max(mx for _, mx in dp)