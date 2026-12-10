"""LeetCode #36 — Valid Sudoku (Medium)

Decide whether a partially filled 9x9 board is valid: no digit repeats in any
row, column, or 3x3 box. Empty cells are ".". (It need not be solvable.)

Idea (hash sets per row, column and box):
    Keep one set of seen digits for each row, each column and each 3x3 box;
    the box for cell (r, c) is (r // 3, c // 3). Scan every filled cell once;
    if its digit is already in any of its three sets, the board is invalid.

Complexity:
    Time  O(1) — always 81 cells (O(n^2) for an n x n board).
    Space O(1) — at most 27 sets of 9 digits.
"""


def is_valid_sudoku(board: list[list[str]]) -> bool:
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    for r in range(9):
        for c in range(9):
            d = board[r][c]
            if d == ".":
                continue
            b = (r // 3) * 3 + c // 3
            if d in rows[r] or d in cols[c] or d in boxes[b]:
                return False
            rows[r].add(d)
            cols[c].add(d)
            boxes[b].add(d)
    return True


VALID = [
    ["5", "3", ".", ".", "7", ".", ".", ".", "."],
    ["6", ".", ".", "1", "9", "5", ".", ".", "."],
    [".", "9", "8", ".", ".", ".", ".", "6", "."],
    ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
    ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
    ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
    [".", "6", ".", ".", ".", ".", "2", "8", "."],
    [".", ".", ".", "4", "1", "9", ".", ".", "5"],
    [".", ".", ".", ".", "8", ".", ".", "7", "9"],
]


def with_cell(r, c, d):
    board = [row[:] for row in VALID]
    board[r][c] = d
    return board


if __name__ == "__main__":
    assert is_valid_sudoku(VALID)
    assert not is_valid_sudoku(with_cell(0, 7, "3"))   # 3 twice in row 0 only
    assert not is_valid_sudoku(with_cell(1, 0, "7"))   # 7 twice in column 0 only
    assert not is_valid_sudoku(with_cell(2, 0, "3"))   # 3 twice in box 0 only
    assert is_valid_sudoku([["."] * 9 for _ in range(9)])
    print("All tests passed.")
