class Solution:
    # thoughts/ideas:
    # - two pointers - starting at both ends
    # - if under target, move left pointer
    # - if above target move right pointer
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i, j = 0, len(nums) - 1
        while i < j:
            sm = nums[i] + nums[j]
            if sm == target:
                return [i + 1, j + 1]
            if sm < target:
                i += 1
            else: 
                j -= 1
        
        return None