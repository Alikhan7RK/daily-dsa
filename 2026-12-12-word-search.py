"""LeetCode #79 — Word Search (Medium)

Return True if word can be spelled on a grid of letters by moving between
horizontally or vertically adjacent cells, using each cell at most once.

Idea (DFS from every cell, marking the path):
    Try each cell as the start. If it matches the current letter, mark it as
    used and look for the next letter in its four neighbours. If none of them
    works, put the letter back so that other paths can still use the cell.

Complexity:
    Time  O(m * n * 3^L) — L = word length; after the first step there are at
          most 3 directions, since the path cannot go straight back.
    Space O(L) — recursion depth; the board itself stores the marks.
"""


def exist(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def search(r: int, c: int, i: int) -> bool:
        """Can word[i:] be spelled starting at cell (r, c)?"""
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False
        if i == len(word) - 1:
            return True
        board[r][c] = "#"  # used on the current path
        found = (
            search(r + 1, c, i + 1)
            or search(r - 1, c, i + 1)
            or search(r, c + 1, i + 1)
            or search(r, c - 1, i + 1)
        )
        board[r][c] = word[i]
        return found

    return any(search(r, c, 0) for r in range(rows) for c in range(cols))


if __name__ == "__main__":
    grid = [list("ABCE"), list("SFCS"), list("ADEE")]
    assert exist(grid, "ABCCED") is True
    assert exist(grid, "SEE") is True
    assert exist(grid, "ABCB") is False  # would need the same B twice
    assert grid == [list("ABCE"), list("SFCS"), list("ADEE")]  # board is restored
    assert exist([["A"]], "A") is True
    print("All tests passed.")
