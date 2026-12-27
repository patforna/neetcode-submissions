from functools import cache

class Solution:
    # thoughts/ideas
    # - recursion / dp
    # - at house i we have a choice to rob(i - 1) or rob(i - 2) + i - choose the max
    def rob_rec(self, nums: List[int]) -> int:

        @cache
        def _rob(i):
            if i <= 1:
                return max(nums[:i + 1])

            return max(_rob(i - 1), _rob(i - 2) + nums[i])

        return _rob(len(nums) - 1)
        
    def rob_dp(self, nums: List[int]) -> int:
        if not nums:
            return -1

        dp = [0] * len(nums)
        dp[0] = nums[0]

        if len(nums) > 1:
            dp[1] = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])

        return dp[-1]

    def rob(self, nums: List[int]) -> int:
        if not nums:
            return -1

        if len(nums) == 1:
            return nums[0]

        u, v = nums[0], max(nums[0], nums[1])

        for i in range(2, len(nums)):
            u, v = v, max(v, u + nums[i])

        return v
