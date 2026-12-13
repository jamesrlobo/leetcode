# 2256. Minimum Average Difference
# https://leetcode.com/problems/minimum-average-difference/
# Beats: 51.78%
def minimumAverageDifference(self, nums: list[int]) -> int:
    n = len(nums)
    # print("n:", n)
    firstSum = 0
    lastSum = sum(nums)
    output = float('inf')
    for i in range(n):
        firstSum += nums[i]
        lastSum -= nums[i]
        # print(firstSum, lastSum)
        if i != n-1:
            absDiff = (abs(int(firstSum/(i+1)) - int(lastSum/(n-i-1))))
        else:
            absDiff = (abs(int(firstSum/(i+1))))
        if absDiff < output:
            output = absDiff
            outputIndex = i
    return outputIndex
