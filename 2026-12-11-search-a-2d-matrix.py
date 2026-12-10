"""LeetCode #74 — Search a 2D Matrix (Medium)

Each row of the matrix is sorted, and each row starts above the previous
row's last value. Return whether target is in the matrix, in O(log(m*n)).

Idea (binary search over a flattened index):
    Read row by row, the matrix is one sorted list of m * n values. Binary
    search positions 0 .. m*n - 1 and map each position k back to its cell
    with divmod(k, n), so no flattened copy is needed.

Complexity:
    Time  O(log(m * n)).
    Space O(1).
"""


def search_matrix(matrix: list[list[int]], target: int) -> bool:
    if not matrix or not matrix[0]:
        return False
    n = len(matrix[0])
    lo, hi = 0, len(matrix) * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        r, c = divmod(mid, n)
        value = matrix[r][c]
        if value == target:
            return True
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


if __name__ == "__main__":
    M = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert search_matrix(M, 3)
    assert not search_matrix(M, 13)
    assert search_matrix(M, 60) and search_matrix(M, 1)
    assert not search_matrix([[1]], 2)
    assert not search_matrix([], 1)
    print("All tests passed.")
