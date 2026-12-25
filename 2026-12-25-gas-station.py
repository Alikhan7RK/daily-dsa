"""LeetCode #134 — Gas Station (Medium)

Stations stand in a circle; station i gives gas[i] and driving to the next
one costs cost[i]. Return a starting station from which you can drive all
the way around, or -1 if none exists.

Idea (reset the start after a deficit):
    If the total gas is less than the total cost, no start works. Otherwise
    one does. Drive from a candidate start and track the tank. If it goes
    negative at station i, no station between the start and i can work
    either: each of them would arrive at i with no more gas than we had. So
    the next candidate is i + 1, with an empty tank.

Complexity:
    Time  O(n) — one pass (plus the two sums).
    Space O(1).
"""

import random


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    if sum(gas) < sum(cost):
        return -1
    tank = start = 0
    for i, (g, c) in enumerate(zip(gas, cost)):
        tank += g - c
        if tank < 0:
            start = i + 1
            tank = 0
    return start


def works(gas, cost, start):
    tank = 0
    n = len(gas)
    for step in range(n):
        i = (start + step) % n
        tank += gas[i] - cost[i]
        if tank < 0:
            return False
    return True


if __name__ == "__main__":
    assert can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert can_complete_circuit([2, 3, 4], [3, 4, 3]) == -1
    assert can_complete_circuit([5], [4]) == 0
    assert can_complete_circuit([3, 1, 1], [1, 2, 2]) == 0
    rng = random.Random(134)
    for _ in range(500):
        n = rng.randint(1, 7)
        gas = [rng.randint(0, 5) for _ in range(n)]
        cost = [rng.randint(0, 5) for _ in range(n)]
        start = can_complete_circuit(gas, cost)
        if start == -1:
            assert not any(works(gas, cost, s) for s in range(n)), (gas, cost)
        else:
            assert works(gas, cost, start), (gas, cost, start)
    print("All tests passed.")
