class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = []
        for i in range(len(nums)):
            result.append(1)

        left = 1
        for i in range(len(nums)):
            result[i] = result[i] * left
            left = left * nums[i]

        right = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] = result[i] * right
            right = right * nums[i]

        return result