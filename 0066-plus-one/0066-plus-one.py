class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = ""
        for i in digits:
            num += str(i)
        result = int(num) + 1
        temp = []
        for i in str(result):
            temp.append(int(i))
        return temp
            
        