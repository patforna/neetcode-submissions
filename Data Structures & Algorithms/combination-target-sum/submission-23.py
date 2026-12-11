class Solution:
    # thoguhts/ideas:
    # - the tricky bit is generating the right tree, i.e. a tree that doesn't have paths containing duplicates (i.e. permutations)
    # - another key piece of information is that every nums[i] is positive, which allows us to stop exploring the tree as soon as the sum is > target
    # - so, if we pick the same element repeatedly until we either hit target or sum > target before proceeding to the remaining elements, 
    #   we are guaranteed to not re-use that element in another place (which would be a permutation)
    # - Example: [2, 2, 5] instead of [2, 5, 2]    
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        result = []
        path = []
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
            dfs(i) # pick nums[i] again
            path.pop()
            dfs(i + 1) # never pick nums[i] again

        dfs(0)
        return result
