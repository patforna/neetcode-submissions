class Solution:
    # thoughts/ideas:
    # - use a new list for the result
    # - sort input by start date
    # - identify overlap: current starts before previous ends
    # - don't add yet, as it might overlap with next
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0]) # sort by start date

        result = [intervals[0]]
        for cur in intervals[1:]:
            prev = result[-1]
            if cur[0] <= prev[1]: # current starts before previous ended - overlap!
                result[-1][1] = max(cur[1], prev[1])
            else:
                result.append(cur)
        
        return result

