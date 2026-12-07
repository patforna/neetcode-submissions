class Solution:
    # thoughts/ideas:
    # backtracking:
    # - for each element, choose whether to add it or not
    # - when reaching a leave, add path
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        result = []
        def dfs(nums, i, path):
            # nonlocal result
            if i == len(nums):
                result.append(path.copy())
                return

            path.append(nums[i])
            dfs(nums, i + 1, path)
            path.pop()
            dfs(nums, i + 1, path)

        dfs(nums, 0, [])
        return result
            