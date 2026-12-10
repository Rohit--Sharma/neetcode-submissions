import math

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Recommended approach: using observation:
        # Ans is always max(prefix_prod, suffix_prod)

        max_prod, prefix_prod, suffix_prod = -math.inf, 1, 1
        for i in range(len(nums)):
            prefix_prod *= nums[i]
            suffix_prod *= nums[len(nums) - i - 1]
            max_prod = max(max_prod, prefix_prod, suffix_prod)
            if prefix_prod == 0:
                prefix_prod = 1
            if suffix_prod == 0:
                suffix_prod = 1
        
        return max_prod