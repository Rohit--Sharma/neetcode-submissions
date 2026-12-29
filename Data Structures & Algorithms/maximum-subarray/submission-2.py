class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum, curr_sum = nums[0], 0
        for num in nums:
            max_sum = max(max_sum, curr_sum + num)
            curr_sum = max(0, curr_sum + num)
        return max_sum
