"""LeetCode #1 — Two Sum (Easy)

Given a list of integers `nums` and an integer `target`, return the indices of
the two numbers that add up to `target`. Exactly one solution exists, and the
same element may not be used twice.

Idea (hash map):
    Walk the list once. For each number x, the partner we need is
    target - x. Keep a dict mapping every value seen so far to its index.
    If the partner is already in the dict, we've found the pair. Otherwise
    store x and move on.

    Checking before storing means an element can't pair with itself, and
    duplicates like [3, 3] with target 6 still work: the first 3 is stored,
    the second 3 finds it.

Complexity:
    Time  O(n) — one pass, each dict lookup/insert is O(1) on average.
    Space O(n) — the dict may hold up to n values.
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}  # value -> index
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]
    print("All tests passed.")
