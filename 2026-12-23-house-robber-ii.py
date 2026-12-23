"""LeetCode #213 — House Robber II (Medium)

The houses stand in a circle, so the first and last houses are neighbours.
Adjacent houses cannot both be robbed. Return the most money you can rob.

Idea (two linear passes):
    The first and last houses can never both be robbed, so the best plan
    skips at least one of them. Solve the straight-line House Robber twice,
    once without the last house and once without the first, and take the
    better result. A single house has no neighbour, so it is handled
    separately.

Complexity:
    Time  O(n) — two linear passes.
    Space O(1) — the passes use index ranges instead of sliced copies.
"""


def rob(nums: list[int]) -> int:
    if len(nums) == 1:
        return nums[0]

    def rob_line(lo, hi):
        prev, cur = 0, 0  # best totals up to two houses back / one house back
        for i in range(lo, hi):
            prev, cur = cur, max(cur, prev + nums[i])
        return cur

    return max(rob_line(0, len(nums) - 1), rob_line(1, len(nums)))


if __name__ == "__main__":
    assert rob([2, 3, 2]) == 3  # 2 and 2 are neighbours in the circle
    assert rob([1, 2, 3, 1]) == 4
    assert rob([1, 2, 3]) == 3
    assert rob([5]) == 5
    assert rob([1, 1]) == 1
    assert rob([200, 3, 140, 20, 10]) == 340  # 200 + 140, skip the last house
    print("All tests passed.")
