class Solution:
    # dp[i] = length of LIS **ending at** i (inclusive)
    # compute dp[] and then return max(dp)
    def lengthOfLIS(self, nums: List[int]) -> int:

        dp = [1] * len(nums) # base case == 1

        for i in range(1, len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)


# nums= 9 1 4 2 3 3 7
#   dp= 1 1 2 1 2 1 3

# nums= 0 3 1 3 2 3
#   dp= 1 2 2 2 3 4