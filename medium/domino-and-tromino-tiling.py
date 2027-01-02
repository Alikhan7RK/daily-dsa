# Idea: counting the ways to finish the last columns gives the recurrence
# f(n) = 2 * f(n - 1) + f(n - 3), with f(0) = 1, f(1) = 1, f(2) = 2 (mod 1e9+7).
# Time: O(n), Space: O(1)

MOD = 10**9 + 7


def num_tilings(n: int) -> int:
    a, b, c = 1, 1, 2  # f(0), f(1), f(2)
    if n < 3:
        return [a, b, c][n]
    for _ in range(n - 2):
        a, b, c = b, c, (2 * c + a) % MOD
    return c


def count_by_search(n):
    """Fill a 2 x n board cell by cell with dominoes and L-trominoes."""
    shapes = [
        [(0, 0), (0, 1)], [(0, 0), (1, 0)],  # dominoes
        [(0, 0), (1, 0), (1, 1)], [(0, 0), (0, 1), (1, 0)],
        [(0, 0), (0, 1), (1, 1)], [(0, 0), (0, 1), (-1, 1)],  # trominoes
    ]

    def solve(filled):
        cells = [(r, c) for c in range(n) for r in range(2) if (r, c) not in filled]
        if not cells:
            return 1
        r0, c0 = cells[0]
        total = 0
        for shape in shapes:
            placed = [(r0 + dr, c0 + dc) for dr, dc in shape]
            if all(0 <= r < 2 and 0 <= c < n and (r, c) not in filled for r, c in placed):
                total += solve(filled | set(placed))
        return total

    return solve(frozenset())


if __name__ == "__main__":
    assert num_tilings(3) == 5
    assert num_tilings(1) == 1
    assert num_tilings(0) == 1
    for n in range(1, 9):
        assert num_tilings(n) == count_by_search(n), n
    assert num_tilings(1000) == 979232805
    print("All tests passed.")
