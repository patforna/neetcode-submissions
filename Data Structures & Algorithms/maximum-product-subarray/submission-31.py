class Solution:
    # key insights: maintain (min, max) because negative numbers can flip min to max
    # dp[i] is the (min, max) possible of any subarray **ending at i**
    def maxProduct(self, nums: List[int]) -> int:

        dp = [(nums[0], nums[0])]
        
        for i in range(1, len(nums)):
            cur = nums[i]
            if dp[i - 1] == (0, 0): # a previous zero, resets the sequence
                dp.append((cur, cur))
            else:
                a = dp[i - 1][0] * cur
                b = dp[i - 1][1] * cur
                mn = min(nums[i], a, b)
                mx = max(nums[i], a, b)
                dp.append((mn, mx))

        return max(mx for _, mx in dp)
