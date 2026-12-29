class Solution:
    def canJump(self, nums: List[int]) -> bool:
        boundary = 0
        for i, num in enumerate(nums):
            if i > boundary:
                return False
            boundary = max(boundary, i + num)
        return True
