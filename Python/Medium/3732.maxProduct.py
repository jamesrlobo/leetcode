# 3732. Maximum Product of Three Elements After One Replacement
# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/description/
# Beats: 53.10%
def maxProduct(self, nums: List[int]) -> int:
    if abs(nums[0]) > abs(nums[1]):
        maxNum1, maxNum2 = nums[0], nums[1]
    else:
        maxNum1, maxNum2 = nums[1], nums[0]
    n = len(nums)
    for i in range(2, n):
        if nums[i] == 0:
            continue
        elif abs(nums[i]) > abs(maxNum1) and abs(nums[i]) > abs(maxNum2):
            maxNum2 = maxNum1
            maxNum1 = nums[i]
        elif abs(nums[i]) > abs(maxNum2):
            maxNum2 = nums[i]
    prod = maxNum1 * maxNum2
    if prod < 0:
        return prod * (-10**5)
    elif prod == 0:
        return 0
    else:
        return prod * (10**5)
