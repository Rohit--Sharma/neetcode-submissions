import math

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # DP state:
        # min_coins[i] = The min number of coins needed to make amount i
        min_coins = [math.inf] * (amount + 1)
        min_coins[0] = 0

        for a in range(1, amount + 1):
            for c in coins:
                if a - c >= 0:
                    min_coins[a] = min(min_coins[a], 1 + min_coins[a - c])

        return -1 if min_coins[-1] == math.inf else min_coins[-1]
