class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums += list(range(len(nums) + 1))
        res = 0
        for n in nums:
            res ^= n
        return res
