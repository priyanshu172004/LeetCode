class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        summ = 0
        for i in range(len(nums)):
            summ += nums[i]
            nums[i] = summ
        
        minAvg = float("inf")
        temp = []
        for i in range(len(nums)):
            frontAvg = nums[i] // (i + 1)
            backAvg = nums[-1] - nums[i]
            div = len(nums) - (i + 1)
            if div == 0:
                backAvg = 0
            else:
                backAvg //= div

            avg = abs(frontAvg - backAvg)
            minAvg = min(minAvg, avg)

            if minAvg == 0:
                return i

            temp.append(minAvg)

        for i in range(len(temp)):
            if temp[i] == minAvg:
                return i
        return -1