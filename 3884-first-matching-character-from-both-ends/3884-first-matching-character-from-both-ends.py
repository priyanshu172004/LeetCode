class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        left = 0
        for right in range(len(s) - 1, -1, -1):
            if s[left] == s[right]:
                return left
            left += 1
        return -1