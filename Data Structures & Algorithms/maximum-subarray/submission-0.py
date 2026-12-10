class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Kadane's algorithm:
        # Keep tracking the subarray sum as long as its positive.

        max_subarray_sum, subarray_sum, curr_sum = nums[0], 0, 0

        for n in nums:
            subarray_sum += n
            max_subarray_sum = max(max_subarray_sum, subarray_sum)

            if subarray_sum < 0:
                subarray_sum = 0

        return max_subarray_sum