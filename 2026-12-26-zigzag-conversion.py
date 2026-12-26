"""LeetCode #6 — Zigzag Conversion (Medium)

Write s in a zigzag over num_rows rows (down the rows, then diagonally back
up, and so on), then read the rows top to bottom.

Idea (walk the rows up and down):
    Keep one string per row and a current row. Put each character in the
    current row, then move one row down, turning around at the top and bottom
    rows. Join the rows at the end. With one row (or more rows than
    characters) the text is unchanged.

Complexity:
    Time  O(n) — each character once.
    Space O(n) — the rows.
"""


def convert(s: str, num_rows: int) -> str:
    if num_rows == 1 or num_rows >= len(s):
        return s
    rows = [[] for _ in range(num_rows)]
    row, step = 0, 1
    for ch in s:
        rows[row].append(ch)
        if row == 0:
            step = 1
        elif row == num_rows - 1:
            step = -1
        row += step
    return "".join("".join(r) for r in rows)


if __name__ == "__main__":
    assert convert("PAYPALISHIRING", 3) == "PAHNAPLSIIGYIR"
    assert convert("PAYPALISHIRING", 4) == "PINALSIGYAHRPI"
    assert convert("A", 1) == "A"
    assert convert("AB", 1) == "AB"
    assert convert("ABC", 5) == "ABC"  # more rows than characters
    assert convert("ABCDE", 2) == "ACEBD"
    print("All tests passed.")
