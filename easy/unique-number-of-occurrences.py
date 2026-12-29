# Idea: count each value; the counts are all different exactly when the set of
# counts is as large as the list of counts.
# Time: O(n), Space: O(n)

from collections import Counter


def unique_occurrences(arr: list[int]) -> bool:
    counts = Counter(arr).values()
    return len(counts) == len(set(counts))


if __name__ == "__main__":
    assert unique_occurrences([1, 2, 2, 1, 1, 3]) is True  # counts 3, 2, 1
    assert unique_occurrences([1, 2]) is False  # both appear once
    assert unique_occurrences([-3, 0, 1, -3, 1, 1, 1, -3, 10, 0]) is True
    assert unique_occurrences([5]) is True
    print("All tests passed.")
