# Idea: the smallest card left must start a group, so it takes the next
# group_size consecutive values. Repeat in sorted order; a gap means failure.
# Time: O(n log n), Space: O(n)

from collections import Counter


def is_n_straight_hand(hand: list[int], group_size: int) -> bool:
    if len(hand) % group_size:
        return False
    counts = Counter(hand)
    for start in sorted(counts):
        need = counts[start]
        if need:
            for v in range(start, start + group_size):
                if counts[v] < need:
                    return False
                counts[v] -= need
    return True


def brute_force(hand, k):
    if not hand:
        return True
    low = min(hand)
    rest = hand[:]
    for v in range(low, low + k):
        if v not in rest:
            return False
        rest.remove(v)
    return brute_force(rest, k)


if __name__ == "__main__":
    import random

    assert is_n_straight_hand([1, 2, 3, 6, 2, 3, 4, 7, 8], 3) is True
    assert is_n_straight_hand([1, 2, 3, 4, 5], 4) is False
    rng = random.Random(846)
    for _ in range(500):
        hand = [rng.randint(0, 6) for _ in range(rng.randint(1, 9))]
        k = rng.randint(1, 4)
        expected = len(hand) % k == 0 and brute_force(hand, k)
        assert is_n_straight_hand(hand, k) == expected, (hand, k)
    print("All tests passed.")
