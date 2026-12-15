class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        left, merge, right = [], [], []

        START, END = 0, 1
        for interval in intervals:
            if interval[END] < newInterval[START]:
                left.append(interval)
            elif interval[START] > newInterval[END]:
                right.append(interval)
            else:
                merge.append(interval)

        merge = [[min(merge[0][START], newInterval[START]), max(merge[-1][END], newInterval[END])]] if merge else [newInterval]

        return left + merge + right
