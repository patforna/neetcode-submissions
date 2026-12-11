# class Solution:
#     # thoughts/ideas:
#     # backtracking:
#     # - for each element, choose whether to add it or not
#     # - when reaching a leave, add path
#     def subsets(self, nums: List[int]) -> List[List[int]]:
        
#         result = []
#         def dfs(nums, i, path):
#             # nonlocal result
#             if i == len(nums):
#                 result.append(path.copy())
#                 return

#             path.append(nums[i])
#             dfs(nums, i + 1, path)
#             path.pop()
#             dfs(nums, i + 1, path)

#         dfs(nums, 0, [])
#         return result


# class Solution:
#     # recursive solution
#     # base case: subset of nothing is empty subset
#     # subset of set s is: union of s and s[0] x subset(s[1:])
#     def subsets(self, nums: List[int]) -> List[List[int]]:
#         if not nums:
#             return [[]]

#         result = self.subsets(nums[1:])
#         return result + [[nums[0]] + ss for ss in result]

class Solution: 
    # dfs + backtracking
    # build tree - pick one number or not per level (two branches)
    # add leafs to result set
    def subsets(self, nums: List[int]) -> List[List[int]]:
        path = []
        results = []
        def dfs(i):
            if i == len(nums):
                results.append(path.copy())
                return

            path.append(nums[i])
            dfs(i + 1)
            path.pop()
            dfs(i + 1)

        dfs(0)
        return results




