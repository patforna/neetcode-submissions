class Solution:
    # thoughts/ideas:
    # - find the place to insert
    # - do a separate pass to merge overlapping intervals

    # 4 cases:
    #   1. creates no overlap
    #   2. creates overlap with previous
    #   3. creates overlap with next
    #   4. creates overlap with previous and next
    def insert(self, intervals: List[List[int]], new: List[int]) -> List[List[int]]:
        
        result = [] # using a new list is easier than modifying the existing one
        for i in range(len(intervals)):            
            cur = intervals[i]
            if new[1] < cur[0]: # new one ends before cur starts -> done
                return result + [new] + intervals[i:]
            
            if cur[1] < new[0]: # cur ends before new one starts -> keep going
                result.append(cur)
            else: # they overlap!
                new = [min(cur[0], new[0]), max(cur[1], new[1])]

        result.append(new)
        return result
        
