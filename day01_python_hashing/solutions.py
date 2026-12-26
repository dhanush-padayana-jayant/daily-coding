"""Day 1 - Python: arrays and hash maps.

Three classic problems, each solved in O(n) time with a dictionary or set.
Run:  python solutions.py
"""
from collections import Counter


def two_sum(nums, target):
    """Return indices (i, j), i < j, with nums[i] + nums[j] == target, else None."""
    seen = {}
    for j, x in enumerate(nums):
        i = seen.get(target - x)
        if i is not None:
            return i, j
        seen[x] = j
    return None


def is_anagram(a, b):
    """True if b is a rearrangement of a (case-sensitive)."""
    return Counter(a) == Counter(b)


def first_unique_char(s):
    """Index of the first non-repeating character, or -1."""
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([1, 2], 10) is None
    assert is_anagram("listen", "silent")
    assert not is_anagram("rat", "car")
    assert first_unique_char("leetcode") == 0
    assert first_unique_char("aabb") == -1
    print("Day 1: all tests passed")
