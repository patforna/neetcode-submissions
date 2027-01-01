from collections import defaultdict

class Solution:
    # key idea:
    # - sliding window
    # - grow while less than k chars to replace
    # - shrink while more than k chars to replace
    # - number of chars to replace -> chars in substring - count of most frequent one
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        count = defaultdict(int)
        l = 0
        for r in range(len(s)):
            count[s[r]] += 1            
            while r + 1 - l - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1

            longest = max(longest, r + 1 - l)

        return longest