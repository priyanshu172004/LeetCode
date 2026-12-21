class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        summ = 0
        for i in range(len(nums)):
            maxx = nums[i]
            minn = nums[i]
            for j in range(i, len(nums)):
                maxx = max(maxx, nums[j])
                minn = min(minn, nums[j])
                opr = maxx - minn
                
                summ += opr
        return summ 