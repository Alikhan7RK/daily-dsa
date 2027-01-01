# Idea: flip each row horizontally (reverse it) and invert every bit (1 - x);
# both steps can be done in one pass over the reversed row.
# Time: O(n^2), Space: O(n^2) for the result


def flip_and_invert_image(image: list[list[int]]) -> list[list[int]]:
    return [[1 - x for x in reversed(row)] for row in image]


if __name__ == "__main__":
    assert flip_and_invert_image([[1, 1, 0], [1, 0, 1], [0, 0, 0]]) == [
        [1, 0, 0], [0, 1, 0], [1, 1, 1]
    ]
    assert flip_and_invert_image([[1, 1, 0, 0], [1, 0, 0, 1], [0, 1, 1, 1], [1, 0, 1, 0]]) == [
        [1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 1], [1, 0, 1, 0]
    ]
    assert flip_and_invert_image([[0]]) == [[1]]
    print("All tests passed.")
