from functools import cache

class Solution:
    # thoughts/ideas
    # - recursion / dp
    # - at house i we have a choice to rob(i - 1) or rob(i - 2) + i - choose the max
    def rob(self, nums: List[int]) -> int:

        @cache
        def _rob(i):
            if i == 0:
                return nums[i]

            if i == 1:
                return max(nums[0], nums[1])
            
            return max(_rob(i - 1), _rob(i - 2) + nums[i])

        return _rob(len(nums) - 1)
        