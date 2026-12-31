# Idea: like scheduling meetings: sort pairs by their end and take each pair
# whose start is after the end of the last pair taken.
# Time: O(n log n), Space: O(n) for the sorted copy


def find_longest_chain(pairs: list[list[int]]) -> int:
    count, end = 0, float("-inf")
    for a, b in sorted(pairs, key=lambda p: p[1]):
        if a > end:
            count += 1
            end = b
    return count


if __name__ == "__main__":
    import random
    from itertools import combinations

    assert find_longest_chain([[1, 2], [2, 3], [3, 4]]) == 2
    assert find_longest_chain([[1, 2], [7, 8], [4, 5]]) == 3
    pairs = [[-10, -8], [8, 9], [-5, 0], [6, 10], [-6, -4], [1, 7], [9, 10], [-4, 7]]
    assert find_longest_chain(pairs) == 4
    rng = random.Random(646)
    for _ in range(200):
        pairs = []
        for _ in range(rng.randint(1, 7)):
            a = rng.randint(-5, 5)
            pairs.append([a, a + rng.randint(1, 4)])
        best = 0
        for size in range(1, len(pairs) + 1):
            for chosen in combinations(sorted(pairs), size):
                if all(x[1] < y[0] for x, y in zip(chosen, chosen[1:])):
                    best = size
        assert find_longest_chain(pairs) == best, pairs
    print("All tests passed.")
