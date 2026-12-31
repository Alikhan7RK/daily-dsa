# Idea: read the cells in row order as one flat list; cell k goes to row
# k // c, column k % c. If the sizes do not match, return the original.
# Time: O(m * n), Space: O(m * n) for the result


def matrix_reshape(mat: list[list[int]], r: int, c: int) -> list[list[int]]:
    flat = [x for row in mat for x in row]
    if len(flat) != r * c:
        return mat
    return [flat[i * c:(i + 1) * c] for i in range(r)]


if __name__ == "__main__":
    assert matrix_reshape([[1, 2], [3, 4]], 1, 4) == [[1, 2, 3, 4]]
    assert matrix_reshape([[1, 2], [3, 4]], 2, 4) == [[1, 2], [3, 4]]  # impossible
    assert matrix_reshape([[1, 2, 3, 4]], 4, 1) == [[1], [2], [3], [4]]
    assert matrix_reshape([[1, 2], [3, 4], [5, 6]], 2, 3) == [[1, 2, 3], [4, 5, 6]]
    print("All tests passed.")
