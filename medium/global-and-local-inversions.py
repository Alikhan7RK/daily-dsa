# Idea: every local inversion is global, so they match only with no inversion
# between non-neighbours: each value is at most one place from its index.
# Time: O(n), Space: O(1)


def is_ideal_permutation(nums: list[int]) -> bool:
    return all(abs(x - i) <= 1 for i, x in enumerate(nums))


if __name__ == "__main__":
    from itertools import permutations

    assert is_ideal_permutation([1, 0, 2]) is True
    assert is_ideal_permutation([1, 2, 0]) is False
    for n in range(1, 8):
        for perm in permutations(range(n)):
            glob = sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
            local = sum(perm[i] > perm[i + 1] for i in range(n - 1))
            assert is_ideal_permutation(list(perm)) == (glob == local), perm
    print("All tests passed.")
