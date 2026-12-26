"""LeetCode #414 — Third Maximum Number (Easy)

Return the third largest distinct value, or the largest if fewer than three
distinct values exist.

Idea (track the top three distinct values):
    Keep first > second > third, starting empty (None). Skip values already
    among them, so duplicates do not count. A new value slots in at the right
    place and pushes the smaller ones down. At the end, if third is still
    None, there were fewer than three distinct values.

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""

import random


def third_max(nums: list[int]) -> int:
    first = second = third = None
    for x in nums:
        if x in (first, second, third):
            continue
        if first is None or x > first:
            first, second, third = x, first, second
        elif second is None or x > second:
            second, third = x, second
        elif third is None or x > third:
            third = x
    return first if third is None else third


def reference(nums):
    distinct = sorted(set(nums), reverse=True)
    return distinct[2] if len(distinct) >= 3 else distinct[0]


if __name__ == "__main__":
    assert third_max([3, 2, 1]) == 1
    assert third_max([1, 2]) == 2  # fewer than three: the maximum
    assert third_max([2, 2, 3, 1]) == 1  # duplicates count once
    assert third_max([1, 1, 2]) == 2
    assert third_max([-2147483648, 1, 2]) == -2147483648
    rng = random.Random(414)
    for _ in range(500):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(1, 8))]
        assert third_max(nums) == reference(nums), nums
    print("All tests passed.")
