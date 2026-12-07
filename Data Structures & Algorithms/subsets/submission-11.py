class Solution:
    # thoughts/ideas:
    # - recursively build it
    # - for each element x
    #   build all subsets of nums without x
    #   add each subset
    #   and each subset + x
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]

        result = []
        x = nums[0]
        new_subsets = self.subsets(nums[1:])
        result.extend(new_subsets)
        result.extend([[x] + ss for ss in new_subsets])

        return result