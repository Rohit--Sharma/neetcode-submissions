import math

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        size = len(prices)

        # DP state:
        # Max profit on day i for being in any of the following states:
        # own, not-own, cool-down
        max_profit = [[0] * 3 for _ in range(size + 1)]

        OWN, NOTOWN, COOLDOWN = 0, 1, 2
        max_profit[0][OWN] = -math.inf

        for i in range(1, size + 1):
            # Max profit while owning a stock: max(
            #    max profit of owning on previous day, # Holding the stock
            #    max profit of buying on previous day) - prices[i] # Buy
            max_profit[i][OWN] = max(max_profit[i - 1][OWN], max_profit[i - 1][NOTOWN] - prices[i - 1])

            # Max profit while not owning a stock: max(
            #    max profit of not-owning on previous day, # Rest
            #    max profit of buying on previous day) - prices[i] # Buy
            max_profit[i][NOTOWN] = max(max_profit[i - 1][NOTOWN], max_profit[i - 1][COOLDOWN])
            max_profit[i][COOLDOWN] = max_profit[i - 1][OWN] + prices[i - 1]

        return max(max_profit[-1])
