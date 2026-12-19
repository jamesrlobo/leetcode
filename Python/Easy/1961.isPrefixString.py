# 1961. Check If String Is a Prefix of Array
# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
# Beats: 100.00%
def isPrefixString(s, words):
    s1 = ""
    for i in words:
        s1+= i
        if s1 == s:
            return True
        elif len(s1) > len(s):
            return False
    return False


s = "iloveleetcode"
words = ["i", "love", "leetcode", "apples"]
print(isPrefixString(s, words))
