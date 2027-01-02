# Idea: sort the values; trees rooted at x = a * b number ways[a] * ways[b] for
# each factor pair, plus 1 for x alone. Sum over all roots mod 1e9+7.
# Time: O(n^2), Space: O(n)

MOD = 10**9 + 7


def num_factored_binary_trees(arr: list[int]) -> int:
    arr = sorted(arr)
    ways = {}
    for x in arr:
        ways[x] = 1
        for a in arr:
            if a * a > x:
                break
            if x % a == 0 and x // a in ways:
                pairs = ways[a] * ways[x // a]
                ways[x] += pairs if a * a == x else 2 * pairs
    return sum(ways.values()) % MOD


def brute_force(arr):
    from functools import lru_cache

    values = set(arr)

    @lru_cache(maxsize=None)
    def trees(x):
        return 1 + sum(trees(a) * trees(x // a) for a in values if x % a == 0 and x // a in values)

    return sum(trees(x) for x in values)


if __name__ == "__main__":
    assert num_factored_binary_trees([2, 4]) == 3
    assert num_factored_binary_trees([2, 4, 5, 10]) == 7
    for arr in ([2, 3, 6, 12, 18, 36], [2, 4, 8, 16, 32], [3, 5, 7], [2, 3, 4, 6, 8, 12, 24]):
        assert num_factored_binary_trees(arr) == brute_force(arr), arr
    print("All tests passed.")
