from functools import reduce

class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums += list(range(len(nums) + 1))
        return reduce(lambda x, y: x ^ y, nums)
