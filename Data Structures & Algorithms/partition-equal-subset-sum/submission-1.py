from pprint import pprint

class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        nums_sum = sum(nums)

        if nums_sum % 2 != 0:
            return False
        
        req_sum = nums_sum // 2
        size = len(nums)

        # DP state
        # curr_sum_possible[w]: Whether after seeing ith element, we can have a sum of w.
        prev_sum_possible = [False] * (req_sum + 1)
        curr_sum_possible = [False] * (req_sum + 1)
        
        prev_sum_possible[0] = True

        for i in range(size):
            for j in range(req_sum + 1):
                if prev_sum_possible[j] == True:
                    curr_sum_possible[j] = True
                    if j + nums[i] < req_sum + 1:
                        curr_sum_possible[j + nums[i]] = True
            
            # print(i, prev_sum_possible, curr_sum_possible)
            if curr_sum_possible[-1] == True:
                return True

            prev_sum_possible = curr_sum_possible
            curr_sum_possible = [False] * (req_sum + 1)

        return False
