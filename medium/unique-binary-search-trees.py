# Idea: with root r, values below r form the left subtree and values above the
# right one, independently. So G(n) = sum of G(r - 1) * G(n - r) over r.
# Time: O(n^2), Space: O(n)


def num_trees(n: int) -> int:
    g = [1] + [0] * n  # g[k] = number of BSTs with k nodes
    for k in range(1, n + 1):
        g[k] = sum(g[r - 1] * g[k - r] for r in range(1, k + 1))
    return g[n]


if __name__ == "__main__":
    from math import comb

    assert num_trees(1) == 1
    assert num_trees(3) == 5
    assert num_trees(4) == 14
    for n in range(1, 20):
        assert num_trees(n) == comb(2 * n, n) // (n + 1), n  # Catalan numbers
    print("All tests passed.")
