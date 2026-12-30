class Solution:
    # thoughts/ideas:
    # - solve it for nums[0:-1] and [1:] with house robber I
    # house robber I:
    # - DP bottom up:
    #   - dp[i] = max possible treasure up to house i
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def _rob(houses):
            if len(houses) == 1:
                return houses[0]

            dp = [houses[0], max(houses[0], houses[1])]

            for i in range(2, len(houses)):
                dp.append(max(dp[i - 2] + houses[i], dp[i - 1]))

            return dp[-1]
        
        return max(_rob(nums[:-1]), _rob(nums[1:]))