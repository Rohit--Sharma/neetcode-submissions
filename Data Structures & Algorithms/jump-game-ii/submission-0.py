class Solution:
    def jump(self, nums: List[int]) -> int:
        boundary = 0
        min_jumps = [len(nums)] * len(nums)
        min_jumps[0] = 0
        for i, num in enumerate(nums):
            boundary = max(boundary, i + num)
            for j in range(i + 1, boundary + 1):
                if j < len(nums):
                    min_jumps[j] = min(min_jumps[j], min_jumps[i] + 1)
        return min_jumps[-1]