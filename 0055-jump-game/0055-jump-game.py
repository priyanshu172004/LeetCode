class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        maxLength = 0
        for i in range(len(nums)):
            if i > maxLength:
                return False
            else:
                maxLength = max(maxLength, nums[i] + i)
                if maxLength == n - 1:
                    return True
        return True






