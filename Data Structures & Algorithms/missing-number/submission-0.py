class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        expected_sum = (n) * (n + 1) // 2
        total = 0
        for n in nums:
            total += n
        return expected_sum - total
