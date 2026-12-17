class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1
            else:
                left[i] = 2

        right = [1] * n
        right[n-2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1
            else:
                right[i] = 2

        res = max(left)

        for i in range(n):
            if i >= 1:
                res = max(res, left[i-1] + 1)
            if i + 1 < n:
                res = max(res, right[i+1] + 1)

            if 1 <= i <= n - 2:
                diff = nums[i+1] - nums[i-1]
                if diff % 2 == 0:
                    d = diff // 2
                    L = left[i-1] if i >= 2 and nums[i-1] - nums[i-2] == d else 1
                    R = right[i+1] if i + 2 < n and nums[i+2] - nums[i+1] == d else 1
                    res = max(res, L + 1 + R)

        return min(res, n)