# 2295. Replace Elements in an Array
# https://leetcode.com/problems/replace-elements-in-an-array/
# Beats: 34.35%
def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
    n = len(nums)
    d = {}
    for i in range(n):
        d[nums[i]] = i
    for op in operations:
        ind = d[op[0]]
        nums[ind] = op[1]
        d[nums[ind]] = ind
    return nums
