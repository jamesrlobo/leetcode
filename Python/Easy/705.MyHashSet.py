# 705. Design HashSet
# https://leetcode.com/problems/design-hashset/
# Beats: 71.00% [As part of Claude OOPS Learning]
class MyHashSet:

    def __init__(self):
        self.wall = [False] * 1000001

    def add(self, key: int) -> None:
        self.wall[key] = True

    def remove(self, key: int) -> None:
        self.wall[key] = False

    def contains(self, key: int) -> bool:
        return self.wall[key]
