class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        greatest = max(candies)
        result = [False] * len(candies)

        for i in range(len(candies)):
            candies[i] += extraCandies
            if candies[i] >= greatest:
                result[i] = True
        return result
            
