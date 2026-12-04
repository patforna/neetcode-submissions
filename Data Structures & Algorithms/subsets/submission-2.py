class Solution:
    # thoughts/ideas:
    # - build tree on the fly
    # - on each node, decide whether to add element at index i or not (2 branches)
    # - level n: 2^n nodes
    # - include path down to leaf node (i.e. subset path) to results
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []

        def dfs(i, subset):
            # leaf: add to result
            if i >= len(nums):
                result.append(subset.copy())
                return
            
            # left branch: add element
            subset.append(nums[i])
            dfs(i + 1, subset)

            # right branch: don't add element
            subset.pop()
            dfs(i + 1, subset)


        dfs(0, [])
        return result                    
