# 2270. Number of Ways to Split Array
# https://leetcode.com/problems/number-of-ways-to-split-array/description/
# Beats: 53.73%
def waysToSplitArray(self, nums: list[int]) -> int:
    n = len(nums)
    firstSplit = 0
    lastSplit = sum(nums)
    output = 0
    for i in range(n-1):
        firstSplit += nums[i]
        lastSplit -= nums[i]
        if firstSplit >= lastSplit:
            output += 1
    return output
