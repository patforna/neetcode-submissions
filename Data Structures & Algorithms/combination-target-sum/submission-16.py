class Solution:
    # thoughts/ideas:    
    # - use dfs/backtracking to generate every *combination*, i.e. [2], [2, 2], [2, 2, 5] but **not** [5, 2, 2]
    # - branch on: pick/repick nums[i] or not - that ensures that we don't generate permutations
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        path = []
        result = []
        def dfs(i):
            if i >= len(nums):
                return

            path_sum = sum(path)
            if path_sum == target:
                result.append(path.copy())
                return
            
            if path_sum > target: # prune
                return

            path.append(nums[i]) # pick same one again
            dfs(i)
            path.pop()
            dfs(i + 1)

        dfs(0)
        return result
