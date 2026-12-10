"""LeetCode #70 — Climbing Stairs (Easy)

You climb n stairs taking 1 or 2 steps at a time. How many distinct ways can
you reach the top?

Idea (dynamic programming):
    The last move onto stair n came from stair n-1 or stair n-2, so
    ways(n) = ways(n-1) + ways(n-2) — the Fibonacci recurrence. Only the
    previous two values are needed, so keep just two variables.

Complexity:
    Time  O(n) — one loop up to n.
    Space O(1) — two running values instead of a full table.
"""


def climb_stairs(n: int) -> int:
    a, b = 1, 1  # ways to reach stair 0 and stair 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(5) == 8
    assert climb_stairs(45) == 1836311903
    print("All tests passed.")
