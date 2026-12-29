class Solution:    
    # dp[i] == can the first i letters in s be split? True/False
    def wordBreak(self, s: str, words: List[str]) -> bool:

        dp = [False] * (len(s) + 1)
        dp[0] = True

        for i in range(1, len(s) + 1):
            for word in words:
                if i < len(word):
                    continue
                
                if word == s[i - len(word):i] and dp[i - len(word)]:
                    dp[i] = True
                    break

        return dp[-1]