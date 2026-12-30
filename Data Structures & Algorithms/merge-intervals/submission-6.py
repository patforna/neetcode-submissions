class Solution:
    # thoughts/ideas:
    # - sort by start date
    # - use a new list to collect results
    # - go through intervals (tip/trick: add 1st to list and start at i=1)
    # - if cur[start] > prev[end] -> no overlap -> add cur / keep going
    # - else merge cur into prev
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        result = [intervals[0]]
        for cur in intervals:
            prev = result[-1]
            if cur[0] > prev[1]:
                result.append(cur)
            else:
                result[-1] = [min(prev[0], cur[0]), max(prev[1], cur[1])]
        
        return result