class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        size = len(s)

        # DP state: 
        # can_segment[i]: If we can segment s[0:i] using wordDict
        can_segment = [False] * (size + 1)
        can_segment[0] = True

        for i in range(size):
            for word in wordDict:
                size_word = len(word)
                if i >= (size_word - 1) and s[i - size_word + 1 : i + 1] == word:
                    can_segment[i + 1] |= can_segment[i - size_word + 1]
                    if can_segment[i + 1] == True:
                        break
        
        return can_segment[-1]
                    