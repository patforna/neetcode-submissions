class Solution:
    # redo #3
    # the tricky bit is building a tree that doesn't contain duplciate combinations
    # we can achieve that by first picking repeatedly the same element on one branch and on the other branch never pick it again.
    # that way, [2, 2, 5] can happpen but [5, 2, 2] can't because all the 2s have already been picked
    # it's a backtracking problem. pruning happens when sum(nums) > target
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        path = []
        results = []
        def dfs(i):
            path_sum = sum(path)
            if i >= len(nums) or path_sum > target:
                return

            if path_sum == target:
                results.append(path.copy())
                return

            path.append(nums[i])
            dfs(i)
            path.pop()
            dfs(i + 1)

        dfs(0)
        return results            