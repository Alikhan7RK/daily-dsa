"""LeetCode #57 — Insert Interval (Medium)

intervals is sorted by start and has no overlaps. Insert new_interval,
merging wherever it overlaps, and return the result.

Idea (before, overlapping, after):
    Walk the list in three phases. Intervals that end before the new one
    starts are copied unchanged. Intervals that start before the new one ends
    overlap it, so they are merged into it by widening its start and end.
    Then add the merged interval, and copy everything left, which lies after
    it.

Complexity:
    Time  O(n) — one pass.
    Space O(n) — for the result.
"""


def insert(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    result = []
    start, end = new_interval
    i, n = 0, len(intervals)
    while i < n and intervals[i][1] < start:
        result.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= end:
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    result.append([start, end])
    result.extend(intervals[i:])
    return result


if __name__ == "__main__":
    assert insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [
        [1, 2], [3, 10], [12, 16]
    ]
    assert insert([], [5, 7]) == [[5, 7]]
    assert insert([[1, 5]], [2, 3]) == [[1, 5]]  # fully inside
    assert insert([[1, 5]], [6, 8]) == [[1, 5], [6, 8]]  # goes after
    assert insert([[3, 5]], [1, 2]) == [[1, 2], [3, 5]]  # goes before
    assert insert([[1, 5]], [5, 7]) == [[1, 7]]  # touching ends merge
    print("All tests passed.")
