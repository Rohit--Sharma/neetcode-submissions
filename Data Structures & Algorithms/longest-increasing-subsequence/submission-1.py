from pprint import pprint

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # DP state:
        # LIS[i]: Length of LIS that ends with nums[i]

        size = len(nums)

        # Every element by itself is a valid increasing subsequence of length 1, so initialize by 1
        LIS = [1] * size

        # For each i, look back at all previous indices and see if you can extend teh subsequence (if nums[i] > nums[j])
        for i in range(size):
            for j in range(i):
                if nums[i] > nums[j]:
                    LIS[i] = max(LIS[i], 1 + LIS[j])
        
        return max(LIS)
