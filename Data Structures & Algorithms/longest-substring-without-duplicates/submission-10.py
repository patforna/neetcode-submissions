class Solution:
    # key idea:
    # - sliding window
    # - grow right bound
    # - maintain a set of chars in the window
    # - if a duplicate would enter the window on the right, shrink the left bound until duplicate is gone
    # - then continue growing right bound
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        longest = 0
        chars = set()
        l = 0 # left bound; right bound below - both inclusive
        for r in range(len(s)):
            while s[r] in chars:
                chars.remove(s[l])
                l += 1
            
            chars.add(s[r])
            longest = max(longest, r - l + 1)

        return longest
