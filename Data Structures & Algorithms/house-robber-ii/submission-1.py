class Solution:
    def rob(self, nums: List[int]) -> int:
        size = len(nums)
        if size == 1:
            return nums[0]

        if size == 2:
            return max(nums[0], nums[1])

        # 2 DP states: one for picking house 0, another for not
        # if we pick house 0, we have to skip last house
        max_money_0 = [0] * (size - 1)
        max_money_0[0], max_money_0[1] = nums[0], nums[0]
        for i in range(2, size - 1):
            max_money_0[i] = max(
                nums[i] + max_money_0[i - 2],
                max_money_0[i - 1]
            )
        
        max_money_1 = [0] * (size - 1)
        max_money_1[0], max_money_1[1] = nums[1], max(nums[1], nums[2])
        for i in range(2, size - 1):
            max_money_1[i] = max(
                nums[i + 1] + max_money_1[i - 2],
                max_money_1[i - 1]
            )

        print(max_money_0, max_money_1)
        return max(max_money_0[-1], max_money_1[-1])
