# 2554. Maximum Number of Integers to Choose From a Range I
# https://leetcode.com/problems/maximum-number-of-integers-to-choose-from-a-range-i/
# Beats: 5.30%
def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
    sum = 0
    count = 0
    for i in range(1, n+1):
        if i not in banned:
            if (sum + i) <= maxSum:
                # print(i)
                sum += i
                count += 1
            else:
                return count
    return count
