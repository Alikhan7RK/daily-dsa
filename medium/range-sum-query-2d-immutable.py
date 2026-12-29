# Idea: pre[r][c] is the sum above-left of (r, c); any rectangle is one prefix
# minus two strips plus the corner they both removed (inclusion-exclusion).
# Time: O(m * n) to build, O(1) per query, Space: O(m * n)


class NumMatrix:
    def __init__(self, matrix: list[list[int]]):
        rows, cols = len(matrix), len(matrix[0])
        self.pre = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows):
            for c in range(cols):
                self.pre[r + 1][c + 1] = (
                    matrix[r][c] + self.pre[r][c + 1] + self.pre[r + 1][c] - self.pre[r][c]
                )

    def sum_region(self, row1: int, col1: int, row2: int, col2: int) -> int:
        p = self.pre
        return p[row2 + 1][col2 + 1] - p[row1][col2 + 1] - p[row2 + 1][col1] + p[row1][col1]


if __name__ == "__main__":
    import random

    m = [
        [3, 0, 1, 4, 2],
        [5, 6, 3, 2, 1],
        [1, 2, 0, 1, 5],
        [4, 1, 0, 1, 7],
        [1, 0, 3, 0, 5],
    ]
    nm = NumMatrix(m)
    assert nm.sum_region(2, 1, 4, 3) == 8
    assert nm.sum_region(1, 1, 2, 2) == 11
    assert nm.sum_region(1, 2, 2, 4) == 12
    rng = random.Random(304)
    for _ in range(300):
        r1, r2 = sorted(rng.sample(range(5), 2)) if rng.random() < 0.8 else [rng.randint(0, 4)] * 2
        c1, c2 = sorted([rng.randint(0, 4), rng.randint(0, 4)])
        expected = sum(m[r][c] for r in range(r1, r2 + 1) for c in range(c1, c2 + 1))
        assert nm.sum_region(r1, c1, r2, c2) == expected
    print("All tests passed.")
