"""LeetCode #605 — Can Place Flowers (Easy)

A flowerbed is a list of 0 (empty) and 1 (planted); no two flowers may be
adjacent. Return True if n new flowers can be planted.

Idea (greedy, plant at the first free spot):
    Scan left to right and plant in every empty plot whose neighbours are both
    empty (the ends count as empty). Planting as early as possible never hurts:
    a flower placed further right could only block more plots, not fewer.
    Stop as soon as n flowers are placed.

Complexity:
    Time  O(m) — one pass over the bed.
    Space O(1) — the bed is a copy here so the caller's list is not changed;
          LeetCode's version may plant in place.
"""

import random
from itertools import product


def can_place_flowers(flowerbed: list[int], n: int) -> bool:
    bed = flowerbed[:]
    for i in range(len(bed)):
        if n <= 0:
            break
        left_empty = i == 0 or bed[i - 1] == 0
        right_empty = i == len(bed) - 1 or bed[i + 1] == 0
        if bed[i] == 0 and left_empty and right_empty:
            bed[i] = 1
            n -= 1
    return n <= 0


def max_plantable(bed):
    """Brute force: the most flowers any valid planting can add."""
    best = 0
    free = [i for i, v in enumerate(bed) if v == 0]
    for choice in product((0, 1), repeat=len(free)):
        trial = bed[:]
        for i, c in zip(free, choice):
            trial[i] = c
        if all(not (trial[i] and trial[i + 1]) for i in range(len(trial) - 1)):
            best = max(best, sum(choice))
    return best


if __name__ == "__main__":
    assert can_place_flowers([1, 0, 0, 0, 1], 1) is True
    assert can_place_flowers([1, 0, 0, 0, 1], 2) is False
    assert can_place_flowers([0], 1) is True
    assert can_place_flowers([0, 0, 1, 0, 0], 2) is True  # both ends count
    assert can_place_flowers([1], 0) is True
    rng = random.Random(605)
    for _ in range(300):
        bed = [0] * rng.randint(1, 9)
        for i in range(len(bed)):
            if rng.random() < 0.3 and (i == 0 or bed[i - 1] == 0):
                bed[i] = 1
        best = max_plantable(bed)
        assert can_place_flowers(bed, best) and not can_place_flowers(bed, best + 1), bed
    print("All tests passed.")
