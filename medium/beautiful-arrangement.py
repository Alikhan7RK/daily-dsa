# Idea: fill positions 1..n in order; a number fits position i if one divides
# the other. Backtrack over unused numbers, tracking them in a bitmask.
# Time: O(k) for k valid partial arrangements (small for n <= 15), Space: O(n)


def count_arrangement(n: int) -> int:
    def place(i, used):
        if i > n:
            return 1
        total = 0
        for x in range(1, n + 1):
            if not used & (1 << x) and (x % i == 0 or i % x == 0):
                total += place(i + 1, used | (1 << x))
        return total

    return place(1, 0)


if __name__ == "__main__":
    from itertools import permutations

    assert count_arrangement(2) == 2
    assert count_arrangement(1) == 1
    for n in range(1, 8):
        expected = sum(
            all(p % i == 0 or i % p == 0 for i, p in enumerate(perm, 1))
            for perm in permutations(range(1, n + 1))
        )
        assert count_arrangement(n) == expected, n
    assert count_arrangement(10) == 700
    print("All tests passed.")
