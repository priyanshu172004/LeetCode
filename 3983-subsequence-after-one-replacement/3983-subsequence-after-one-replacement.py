class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # suf[i] = latest index in t where s[i:] can start (-1 if impossible)
        suf = [-1] * (n + 1)
        suf[n] = m
        i, j = n - 1, m - 1
        while i >= 0 and j >= 0:
            if s[i] == t[j]:
                suf[i] = j
                i -= 1
            j -= 1

        # Your two-pointer loop
        left = right = 0
        while left < n and right < m:
            if s[left] == t[right]:
                left += 1
            elif suf[left + 1] > right:
                # replace s[left] with t[right]; the rest of s fits after it
                return True
            right += 1

        return left == n