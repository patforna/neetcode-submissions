class Solution:
    # sort by start date
    # if cur starts < prev ends -> greedily remove the one with the later end date
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[0])

        count = 0
        prev = intervals[0]
        for cur in intervals[1:]:
            if prev[1] <= cur[0]:
                prev = cur
                continue
            
            count += 1
            if prev[1] > cur[1]:
                prev = cur
        
        return count