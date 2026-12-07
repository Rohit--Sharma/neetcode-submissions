class Solution:
    def rob(self, nums: List[int]) -> int:
        size = len(nums)
        if size == 1:
            return nums[0]

        max_money = [0] * size
        max_money[0], max_money[1] = nums[0], max(nums[0], nums[1])
        for i in range(2, size):
            max_money[i] = max(
                nums[i] + max_money[i - 2],
                max_money[i - 1]
            )
        
        return max_money[-1]