# Idea: give each value its position in arr2 as a rank; values not in arr2 go
# after all ranked ones in ascending order. Sort by (rank, value).
# Time: O(n log n), Space: O(n)


def relative_sort_array(arr1: list[int], arr2: list[int]) -> list[int]:
    rank = {v: i for i, v in enumerate(arr2)}
    return sorted(arr1, key=lambda v: (rank.get(v, len(arr2)), v))


if __name__ == "__main__":
    assert relative_sort_array([2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]) == [
        2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19
    ]
    assert relative_sort_array([28, 6, 22, 8, 44, 17], [22, 28, 8, 6]) == [22, 28, 8, 6, 17, 44]
    assert relative_sort_array([5, 3, 1], []) == [1, 3, 5]
    print("All tests passed.")
