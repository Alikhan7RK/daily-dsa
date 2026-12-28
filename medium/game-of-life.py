# Idea: update in place by storing the next state in bit 1 and keeping the
# current state in bit 0, so neighbours still read the old value; then shift.
# Time: O(m * n), Space: O(1)


def game_of_life(board: list[list[int]]) -> None:
    rows, cols = len(board), len(board[0])
    for r in range(rows):
        for c in range(cols):
            live = sum(
                board[i][j] & 1
                for i in range(max(0, r - 1), min(rows, r + 2))
                for j in range(max(0, c - 1), min(cols, c + 2))
            ) - (board[r][c] & 1)
            if live == 3 or (live == 2 and board[r][c] & 1):
                board[r][c] |= 2
    for r in range(rows):
        for c in range(cols):
            board[r][c] >>= 1


def step(board):
    board = [row[:] for row in board]
    game_of_life(board)
    return board


if __name__ == "__main__":
    assert step([[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]) == [
        [0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]
    ]
    assert step([[1, 1], [1, 0]]) == [[1, 1], [1, 1]]
    blinker = [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
    assert step(step(blinker)) == blinker  # period 2
    assert step([[1]]) == [[0]]  # dies alone
    print("All tests passed.")
