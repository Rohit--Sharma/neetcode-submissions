import math

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Kadane's algorithm using DP:
        global_max_prod, max_prod, min_prod = nums[0], 1, 1

        for n in nums:
            new_prod = n  # Start a new subsequence at n
            curr_max_prod = max_prod * n # Extend previous subsequence
            curr_min_prod = min_prod * n # Extend previous subsequence

            max_prod = max(n, curr_max_prod, curr_min_prod)
            min_prod = min(n, curr_max_prod, curr_min_prod)
            global_max_prod = max(global_max_prod, max_prod)
        
        return global_max_prod
