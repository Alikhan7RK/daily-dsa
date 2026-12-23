"""LeetCode #416 — Partition Equal Subset Sum (Medium)

Return True if nums can be split into two groups with equal sums.

Idea (0/1 knapsack on half the sum):
    Two equal groups each sum to total / 2, so an odd total is impossible.
    Otherwise the question is whether some subset sums to target = total / 2.
    Keep reachable[s] = "some subset of the numbers seen so far sums to s".
    For each number x, mark s reachable if s - x was. Loop s downwards so each
    number is used at most once.

Complexity:
    Time  O(n * target) — each number updates up to target entries.
    Space O(target) — one boolean table.
"""


def can_partition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    reachable = [True] + [False] * target
    for x in nums:
        for s in range(target, x - 1, -1):
            if reachable[s - x]:
                reachable[s] = True
    return reachable[target]


if __name__ == "__main__":
    assert can_partition([1, 5, 11, 5]) is True  # [1, 5, 5] and [11]
    assert can_partition([1, 2, 3, 5]) is False  # total 11 is odd
    assert can_partition([1, 1]) is True
    assert can_partition([1]) is False
    assert can_partition([2, 2, 3, 5]) is False  # even total, still impossible
    assert can_partition([3, 3, 3, 4, 5]) is True  # [3, 3, 3] and [4, 5]
    print("All tests passed.")
