class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hashMap = {}

        for i in range(len(nums)):
            hashMap[nums[i]] = i

        for i in range(len(operations)):
            first = operations[i][0]
            second = operations[i][1]

            index = hashMap[first]

            nums[index] = second

            del hashMap[first]
            hashMap[second] = index

        return nums