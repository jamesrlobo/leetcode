# 1844. Replace All Digits with Characters
# https://leetcode.com/problems/replace-all-digits-with-characters/
# Beats: 100.00%
def replaceDigits(self, s: str) -> str:
    new_str = ""
    alphabets = string.ascii_letters
    for i in range(len(s)):
        if s[i].isnumeric():
            new_str += alphabets[alphabets.index(s[i-1]) + int(s[i])]
        else:
            new_str += s[i]
    return new_str
