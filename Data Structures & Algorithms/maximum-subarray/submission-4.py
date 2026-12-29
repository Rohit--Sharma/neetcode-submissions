from functools import reduce

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = reduce(lambda sums, num: [max(num, sums[0] + num), max(sums[1], max(num, sums[0] + num))], nums, [0, nums[0]])
        return res[1]