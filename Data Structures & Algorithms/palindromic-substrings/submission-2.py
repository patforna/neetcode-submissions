class Solution:    
    # thoughts/ideas
    # - same idea as for longest palindrome:
    #   - iterate through string
    #   - try to form a palindrom by starting at s[i] and expanding outwards (odd length)
    #   - do the same but start at s[i] and s[i + 1] to find even length palindromes
    # - count
    def countSubstrings(self, s: str) -> int:
        
        count = 0
        # odd length
        for i in range(len(s)):
            for j in range(len(s)):
                l, r = i - j, i + j
                if l < 0 or r >= len(s) or s[l] != s[r]:
                    break
                count += 1

        # even length
        for i in range(len(s)):
            for j in range(len(s)):
                l, r = i - j, i + j + 1
                if l < 0 or r >= len(s) or s[l] != s[r]:
                    break
                count += 1
        
        return count