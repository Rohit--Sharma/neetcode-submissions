import math

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        own, not_own, cool_down = -math.inf, 0, 0
        for price in prices:
            own, not_own, cool_down = max(own, not_own - price), max(not_own, cool_down), own + price

        return max(own, not_own, cool_down)
