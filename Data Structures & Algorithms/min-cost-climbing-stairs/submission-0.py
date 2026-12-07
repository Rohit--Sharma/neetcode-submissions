class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        size = len(cost)
        min_cost = [0] * (size + 2)
        min_cost[0], min_cost[1] = cost[0], cost[1]
        for i in range(2, size + 2):
            curr_cost = cost[i] if i < size else 0
            min_cost[i] = curr_cost + min(min_cost[i - 1], min_cost[i - 2])
        print(min_cost)

        return min(min_cost[-1], min_cost[-2])