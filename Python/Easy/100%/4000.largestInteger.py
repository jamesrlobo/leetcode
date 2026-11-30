# 4000. Largest Integer With Given Digit Sum
# https://leetcode.com/problems/largest-integer-with-given-digit-sum/
# Beats: 100.00% [Copied from solutions]
def largestInteger(self, n: int, s: int) -> int:
    if s > (9*n):
        return -1
    if s == 0:
        return 0
    output = []
    for i in range(n):
        d = min(9, s)
        output.append(str(d))
        s -= d
    return int("".join(output))
