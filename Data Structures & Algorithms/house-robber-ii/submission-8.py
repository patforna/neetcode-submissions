from functools import cache

class Solution:
    # key insight:
    # run house robbers I on nums[1:] and nums[:-1] and pick the max
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.rob_one(nums[1:]), self.rob_one(nums[:-1]))
    
    def rob_one(self, nums: List[int]) -> int:
        if not nums:
            return 0

        @cache
        def _rob(i):
            if i == 0:
                return nums[0]
            
            if i == 1:
                return max(nums[0], nums[1])
            
            return max(_rob(i - 1), _rob(i - 2) + nums[i])
        
        return _rob(len(nums) - 1)