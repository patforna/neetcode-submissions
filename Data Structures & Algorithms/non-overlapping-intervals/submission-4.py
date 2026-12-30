class Solution:
    # thoughts/ideas:
    # key insight: greedily remove overlapping interval with later end date
    # - sort by start date
    # - if prev[end] <= cur[start] -> all good
    # - else remove/skip the one with the later end date and continue
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[0])

        removal_count = 0
        prev = intervals[0]
        for i in range(1, len(intervals)):
            cur = intervals[i]
            if prev[1] <= cur[0]:
                prev = cur
            else:                
                if prev[1] > cur[1]:
                    prev = cur
                removal_count += 1                

        return removal_count