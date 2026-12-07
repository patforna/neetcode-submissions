from collections import defaultdict

class Solution:
    # thoughts/ideas:
    # - backtracking
    # - the tricky bit is to build the right tree, i.e. build a tree that can't contain duplicates/permutations, because that option space would be much larger
    # - so, the branching decision is to decide whether to include the element or not (e.g. [2]), and keep picking the same element ([2,2], [2,2,2], etc.) until we are above target.
    #   this guarantees that later on, we don't have another option, where we'd have 2 somewhere else (e.g. [5, 2] or [5, 2, 2]).
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        path = []
        result = []
        def dfs(i):            
            if i >= len(nums):
                return 
            
            path_sum = sum(path)
            if path_sum > target:
                return

            if path_sum == target:
                result.append(path.copy())
                return

            path.append(nums[i])
            dfs(i)
            path.pop()
            dfs(i + 1)

        dfs(0)
        return result