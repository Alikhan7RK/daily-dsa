# Idea: arr is a permutation of 0..n-1. A chunk can end at i exactly when the
# first i + 1 values are 0..i, i.e. when their maximum equals i.
# Time: O(n), Space: O(1)


def max_chunks_to_sorted(arr: list[int]) -> int:
    chunks = top = 0
    for i, x in enumerate(arr):
        top = max(top, x)
        if top == i:
            chunks += 1
    return chunks


if __name__ == "__main__":
    from itertools import combinations, permutations

    assert max_chunks_to_sorted([4, 3, 2, 1, 0]) == 1
    assert max_chunks_to_sorted([1, 0, 2, 3, 4]) == 4
    assert max_chunks_to_sorted([0]) == 1
    for n in range(1, 7):
        for perm in permutations(range(n)):
            arr = list(perm)
            best = 0
            for cuts in range(n):
                for where in combinations(range(1, n), cuts):
                    bounds = [0, *where, n]
                    pieces = [sorted(arr[a:b]) for a, b in zip(bounds, bounds[1:])]
                    if [x for p in pieces for x in p] == sorted(arr):
                        best = max(best, cuts + 1)
            assert max_chunks_to_sorted(arr) == best, arr
    print("All tests passed.")
