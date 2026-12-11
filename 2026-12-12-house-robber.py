"""LeetCode #198 — House Robber (Medium)

Given the money in each house on a street, return the most that can be robbed
without robbing two adjacent houses.

Idea (rob or skip each house):
    At each house there are two options: skip it and keep the best total so
    far, or rob it and add its money to the best total from two houses back.
    Take the larger one. Only the last two totals are ever needed, so two
    variables replace the DP table.

Complexity:
    Time  O(n) — single pass.
    Space O(1) — two running totals.
"""


def rob(nums: list[int]) -> int:
    two_back = one_back = 0
    for money in nums:
        two_back, one_back = one_back, max(one_back, two_back + money)
    return one_back


if __name__ == "__main__":
    assert rob([1, 2, 3, 1]) == 4
    assert rob([2, 7, 9, 3, 1]) == 12
    assert rob([2, 1, 1, 2]) == 4  # skips two houses in a row
    assert rob([5]) == 5
    assert rob([]) == 0
    print("All tests passed.")
