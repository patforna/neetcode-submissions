class Solution:
    # core idea:
    # - go from left to right putting days on a stack that are waiting for a hotter day
    # - if a hotter day comes along, pop the waiting days from the stack and record the answer (i.e. today - waiting day)
    def dailyTemperatures(self, temps: List[int]) -> List[int]:
        
        result = [0] * len(temps)
        waiting_days = []
        for i in range(len(temps)): # i == today
            temp = temps[i]
            while waiting_days and temp > temps[waiting_days[-1]]:
                day = waiting_days.pop()
                result[day] = i - day
            
            waiting_days.append(i)
        
        return result