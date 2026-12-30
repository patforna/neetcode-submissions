class Solution:
    # dp[i] = True if s[:i] can be broken into words.
    def wordBreak(self, s: str, words: List[str]) -> bool:
        
        dp = [False] * (len(s) + 1)
        dp[0] = True # base case s[:0] -> "" -> True

        for i in range(1, len(s) + 1):
            for word in words:
                if i < len(word):
                    continue
                    
                if s[i - len(word):i] == word and dp[i - len(word)]:
                    dp[i] = True
                    break

        return dp[-1]