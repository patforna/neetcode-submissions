class Solution:
    # thoughts/ideas:
    # - sorted by start time -> check
    # - use a new list for the result
    # - go through intervals in sorted order
    #   - if new[end] < cur[start] -> add there + rest -> done
    #   - if new[start] > cur[end] -> add cur to list (don't add new yet, there could be others before)
    #   - else -> overlap! merge cur and new. don't add them yet, as they might overlap with the next one
    # - don't forget to add new before returning
    def insert(self, intervals: List[List[int]], new: List[int]) -> List[List[int]]:
        result = []
        for i, cur in enumerate(intervals):
            if new[1] < cur[0]: # end before cur starts?
                return result + [new] + intervals[i:]
            if new[0] > cur[1]: # start after cur ends?
                result.append(cur)
            else: # overlap - merge/extend both ends
                new = [min(cur[0], new[0]), max(cur[1], new[1])]

        result.append(new)

        return result
