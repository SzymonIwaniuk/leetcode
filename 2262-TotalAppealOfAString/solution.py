class Solution:
    def appealSum(self, s: str) -> int:
        # nlogn max
        # dp
        # dp[i] number of total appeal of all substrings to index i
        
        n = len(s)
        dp = [0] * n
        dp[0] = 1
        last_seen = {s[0]: 0}
        
        # ab
        # dp[0] = 1
        # dp[1] = 4

        for i in range(1, n):
            prev = last_seen.get(s[i], -1)
            dp[i] = dp[i - 1] + (i - prev)
            last_seen[s[i]] = i

        return sum(dp)
