class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        left = 0
        right = len(nums) - 1

        while left <= right:
            if nums[left] % 2 != 0 and nums[right] % 2 == 0:
                self.swap(nums, left, right)
                left += 1
                right -= 1

            elif nums[left] % 2 == 0 and nums[right] % 2 != 0:
                left += 1

            elif nums[left] % 2 == 0 and nums[right] % 2 == 0:
                left += 1

            elif nums[left] % 2 != 0 and nums[right] % 2 != 0:
                right -= 1

        return nums

    def swap(self, nums: list[int], a: int, b: int) -> None:
        temp = nums[a]
        nums[a] = nums[b]
        nums[b] = temp