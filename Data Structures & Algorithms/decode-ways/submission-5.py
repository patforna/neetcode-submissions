from functools import cache

class Solution:
    # key insight:
    # - use recursion to solve the subproblems
    # - look at the last two characters and see if they are valid (e.g. 20 -> 20 but not 0)
    # - ways to encode s[0:i] is then the sum of ways to encode s[0:i - 1] and s[0:i - 2] (if valid)
    def numDecodings(self, s: str) -> int:
        
        @cache
        def ways(i):
            if i < 0:
                return 1
            
            result = 0

            last = int(s[i])            
            if last != 0:
                result = ways(i - 1)
            
            if i >= 1:
                last_two = int(s[i - 1:i + 1])
                if 10 <= last_two <= 26:
                    result += ways(i - 2)

            return result

        return ways(len(s) - 1)
