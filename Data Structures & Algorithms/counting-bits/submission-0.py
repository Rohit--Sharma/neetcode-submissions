class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for x in range(n + 1):
            count = 0
            while x:
                count += (x & 1)
                x >>= 1
            res.append(count)
        
        return res
