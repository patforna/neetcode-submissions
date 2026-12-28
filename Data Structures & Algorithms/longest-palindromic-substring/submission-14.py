class Solution:
    # thoughts/ideas
    # - iterate through string
    # - at each char, assume it's the center of an (odd length) palindrome and extend outwards
    # - keep track of longest
    # - do the same but starting with two pointers at at i and i + 1 to also find even length palindromes
    # - Time: O(n^2). Space: O(1)
    def longestPalindrome(self, s: str) -> str:
        max_l, max_r = 0, 0
        # finds odd length palindromes
        for i in range(len(s)):        
            for j in range(1, len(s)):
                l = i - j
                r = i + j
                if l < 0 or r >= len(s) or s[l] != s[r]:
                    break
                if r - l > max_r - max_l:
                    max_r, max_l = r, l
        
        # finds even length palindromes
        for i in range(len(s)):
            for j in range(len(s)):
                l = i - j
                r = i + j + 1
                if l < 0 or r >= len(s) or s[l] != s[r]:
                    break
                if r - l > max_r - max_l:
                    max_r, max_l = r, l

        return s[max_l:max_r + 1]