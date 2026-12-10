class Solution:
    def isValid(self, s: str) -> bool:
        encodings = {str(i) for i in range(1, 27)}
        return s in encodings

    def numDecodings(self, s: str) -> int:
        if s[0] == '0':
            return 0
        
        size = len(s)
        if size == 1:
            return 1
        
        num_decodings = [0] * (size + 1)
        num_decodings[0] = 1
        num_decodings[1] = 1

        for i in range(1, size):
            if self.isValid(s[i]):
                num_decodings[i + 1] += num_decodings[i]
            if self.isValid(s[i - 1 : i + 1]):
                num_decodings[i + 1] += num_decodings[i - 1]
        
        return num_decodings[-1]
