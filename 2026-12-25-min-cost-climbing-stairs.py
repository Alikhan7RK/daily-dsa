"""LeetCode #746 — Min Cost Climbing Stairs (Easy)

cost[i] is paid when you step off stair i, and each move climbs one or two
stairs. You may start on stair 0 or 1. Return the cheapest way to get past the
last stair.

Idea (DP over the last two steps):
    Let reach[i] be the cheapest cost to stand on stair i. Starting is free,
    so reach[0] = reach[1] = 0. You arrive at stair i from i - 1 (paying
    cost[i - 1]) or from i - 2 (paying cost[i - 2]). The top is "stair n".
    Each value only needs the previous two, so two variables are enough.

Complexity:
    Time  O(n) — one pass.
    Space O(1).
"""


def min_cost_climbing_stairs(cost: list[int]) -> int:
    two_back, one_back = 0, 0  # reach[i - 2], reach[i - 1]
    for i in range(2, len(cost) + 1):
        two_back, one_back = one_back, min(one_back + cost[i - 1], two_back + cost[i - 2])
    return one_back


if __name__ == "__main__":
    assert min_cost_climbing_stairs([10, 15, 20]) == 15  # start on 15, jump two
    assert min_cost_climbing_stairs([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) == 6
    assert min_cost_climbing_stairs([0, 0]) == 0
    assert min_cost_climbing_stairs([5, 10]) == 5
    print("All tests passed.")
