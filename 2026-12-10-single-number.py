"""LeetCode #136 — Single Number (Easy)

Every element appears twice except one. Find that one, in linear time and
constant extra space.

Idea (XOR):
    XOR has two handy properties: x ^ x = 0 and x ^ 0 = x, and order doesn't
    matter. XOR-ing every number together cancels each pair to 0, leaving
    only the number that appears once.

Complexity:
    Time  O(n) — one pass.
    Space O(1) — a single accumulator.
"""


def single_number(nums: list[int]) -> int:
    result = 0
    for x in nums:
        result ^= x
    return result


if __name__ == "__main__":
    assert single_number([2, 2, 1]) == 1
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([1]) == 1
    assert single_number([-3, 7, 7]) == -3
    assert single_number([0, 5, 5]) == 0
    print("All tests passed.")
