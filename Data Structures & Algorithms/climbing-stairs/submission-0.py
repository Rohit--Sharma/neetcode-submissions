class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 3:
            return n

        prev_prev_ways = 1
        prev_ways = 2

        for i in range(3, n + 1):
            curr = prev_prev_ways + prev_ways
            prev_prev_ways, prev_ways = prev_ways, curr
        
        return curr
