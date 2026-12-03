class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        len_s, len_t = len(text1), len(text2)
        lcs_dp = [[0] * (len_t + 1) for _ in range(len_s + 1)]

        for i in range(1, len_s + 1):
            for j in range(1, len_t + 1):
                if text1[i - 1] == text2[j - 1]:
                    lcs_dp[i][j] = 1 + lcs_dp[i - 1][j - 1]
                else:
                    lcs_dp[i][j] = max(lcs_dp[i - 1][j], lcs_dp[i][j - 1])

        return lcs_dp[-1][-1]
        