class Solution:
    # thoughts/idea:
    # - pick an element x
    # - recursively generate subsets for nums without x
    # - for each generated subset, generate new subsets by adding x to the existing ones
    # - base case: empty subset
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]

        result = []
        for subs in self.subsets(nums[1:]):
            result.append(subs)
            result.append(subs + [nums[0]])

        return result