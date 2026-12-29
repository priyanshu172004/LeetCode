class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        temp = []
        for num in nums:
            if num % 2 == 0:
                temp.append(num)
        for num in nums:
            if num % 2 != 0:
                temp.append(num)
        return temp
        
        