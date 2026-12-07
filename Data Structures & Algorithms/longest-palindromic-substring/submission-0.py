class Solution:
    def longestPalindrome(self, s: str) -> str:
        # O(n^2) algo:
        # For each index, expand on both sides as long as it can form a palindrome.
        # Also loop for index between each characters
        
        size = len(s)
        longest = ''
        for i in range(size):
            curr = s[i]
            dist = 1
            while i - dist >= 0 and i + dist < size and s[i - dist] == s[i + dist]:
                curr = s[i - dist] + curr + s[i + dist]
                dist += 1
            if len(curr) > len(longest):
                longest = curr

        for i in range(size - 1):
            if s[i] != s[i + 1]:
                continue
            curr = s[i] + s[i + 1]
            dist = 1
            while i - dist >= 0 and i + dist + 1 < size and s[i - dist] == s[i + dist + 1]:
                curr = s[i - dist] + curr + s[i + dist + 1]
                dist += 1
            if len(curr) > len(longest):
                longest = curr
        
        return longest
