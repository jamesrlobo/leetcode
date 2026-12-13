# 4134. K-Step Array Simulation
# https://leetcode.com/problems/k-step-array-simulation/description/
# Beats: 61.60%
def simulateArray(self, nums: list[int], k: int) -> list[int]:
    n = len(nums)
    updated = nums.copy()
    x = 0
    while x < k:
        # print("k:", x)
        for i in range(n):
            change = 0
            if i == 0:
                if nums[i] <= nums[i+1]:
                    change -= 1
            elif i == (n-1):
                if nums[i] > nums[i-1]:
                    change += 1
            else:
                if nums[i] > nums[i-1]:
                    change += 1
                if nums[i] <= nums[i+1]:
                    change -= 1
            updated[i] = nums[i] + change
            # print("Change:", change)
        # print("Updated:", updated)
        nums = updated.copy()
        x += 1
    return updated
