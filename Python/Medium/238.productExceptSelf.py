# 238. Product of Array Except Self
# https://leetcode.com/problems/product-of-array-except-self/description/
# Beats: 92.87%
import math
def productExceptSelf(self, nums: List[int]) -> List[int]:
    n = len(nums)
    output = []
    prefix = 1
    suffix = math.prod(nums)
    for i in range(n):
        if nums[i] != 0:
            output.append(int(suffix/nums[i]))
        else:
            # print(nums[:i], nums[i+1:])
            if 0 in nums[:i] and 0 in nums[i:]:
                output.append(suffix)
            else:
                output.append(math.prod(nums[:i])*(math.prod(nums[i+1:])))
    return output
