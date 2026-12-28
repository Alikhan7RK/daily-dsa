# Idea: build row k in one list; going right to left, each entry becomes itself
# plus its left neighbour, which still holds the previous row's value.
# Time: O(k^2), Space: O(k)


def get_row(row_index: int) -> list[int]:
    row = [1] * (row_index + 1)
    for i in range(2, row_index + 1):
        for j in range(i - 1, 0, -1):
            row[j] += row[j - 1]
    return row


if __name__ == "__main__":
    from math import comb

    assert get_row(0) == [1]
    assert get_row(1) == [1, 1]
    assert get_row(3) == [1, 3, 3, 1]
    assert get_row(4) == [1, 4, 6, 4, 1]
    for k in range(25):
        assert get_row(k) == [comb(k, j) for j in range(k + 1)], k
    print("All tests passed.")
