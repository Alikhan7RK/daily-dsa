"""LeetCode #118 — Pascal's Triangle (Easy)

Return the first num_rows rows of Pascal's triangle.

Idea (build each row from the previous one):
    Every row starts and ends with 1. Each inner value is the sum of the two
    values above it: row[j] = previous[j - 1] + previous[j].

Complexity:
    Time  O(n^2) — the rows have 1 + 2 + ... + n values in total.
    Space O(n^2) — for the output; no extra space beyond it.
"""


def generate(num_rows: int) -> list[list[int]]:
    rows = []
    for i in range(num_rows):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
        rows.append(row)
    return rows


if __name__ == "__main__":
    assert generate(5) == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert generate(1) == [[1]]
    assert generate(0) == []
    assert generate(7)[-1] == [1, 6, 15, 20, 15, 6, 1]
    print("All tests passed.")
