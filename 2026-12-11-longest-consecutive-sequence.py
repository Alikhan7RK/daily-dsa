"""LeetCode #128 — Longest Consecutive Sequence (Medium)

Return the length of the longest run of consecutive integers that can be
formed from the values in nums (order in the list doesn't matter), in O(n).

Idea (hash set, count only from run starts):
    Put every value in a set. A value x starts a run only if x - 1 is not in
    the set; from each start, count upward while x + 1, x + 2, ... exist.
    Because counting begins only at starts, each value is stepped over once.

Complexity:
    Time  O(n) — each value is visited a constant number of times.
    Space O(n) — the set.
"""


def longest_consecutive(nums: list[int]) -> int:
    values = set(nums)
    best = 0
    for x in values:
        if x - 1 not in values:
            length = 1
            while x + length in values:
                length += 1
            best = max(best, length)
    return best


if __name__ == "__main__":
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0
    assert longest_consecutive([1, 2, 0, 1]) == 3
    assert longest_consecutive([-2, -1, 5]) == 2
    print("All tests passed.")
