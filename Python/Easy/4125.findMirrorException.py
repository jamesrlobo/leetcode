# 4125. Find the Mirror Exception
# https://leetcode.com/problems/find-the-mirror-exception/description/
# Beats: 13.41%
def findMirrorException(nums):
    for num in set(nums):
        temp = int(str(num)[::-1])
        if temp not in nums:
            return num
    return -1


nums = [19, 18, 18, 18, 91]
# nums = [7]
print(findMirrorException(nums))
