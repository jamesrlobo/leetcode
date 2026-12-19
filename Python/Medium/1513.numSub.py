# 1513. Number of Substrings With Only 1s
# https://leetcode.com/problems/number-of-substrings-with-only-1s/description/
# Beats: 98.05%
def numSub(self, s: str) -> int:
    subs = s.split("0")
    mod = (10**9)+7
    output = 0
    for x in subs:
        if "1" in x:
            n = x.count("1")
            output += ((n+1)*n)//2
    return output%mod
