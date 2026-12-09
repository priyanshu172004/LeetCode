class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        maxSum = -float("inf")
        minSum = float("inf")

        maxCurr = 0
        minCurr = 0
        summ = 0
        for num in nums:
            maxCurr = max(num, maxCurr + num)
            maxSum = max(maxSum, maxCurr)

            minCurr = min(num, minCurr + num)
            minSum = min(minSum, minCurr)

            summ += num

        if maxSum < 0:
            return maxSum

        return max(maxSum, summ - minSum)

            